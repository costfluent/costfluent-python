"""Verify a Costfluent webhook delivery and read its body.

Costfluent signs every delivery the Standard Webhooks way (``webhook-id``, ``webhook-timestamp``,
``webhook-signature``) and, for receivers written before that, with ``X-Costfluent-Signature``::

    from costfluent.webhooks import WebhookVerificationError, verify_webhook

    try:
        event = verify_webhook(request.body, request.headers, secret)
    except WebhookVerificationError:
        return 400
    if event["event_type"] == "budget_alert":
        ...
"""

from __future__ import annotations

import base64
import binascii
import datetime
import hashlib
import hmac
import json
import re
from collections.abc import Mapping
from typing import Any, TypedDict

__all__ = [
    "LEGACY_SIGNATURE_HEADER",
    "WEBHOOK_ID_HEADER",
    "WEBHOOK_SIGNATURE_HEADER",
    "WEBHOOK_TIMESTAMP_HEADER",
    "WEBHOOK_TOLERANCE",
    "WebhookEvent",
    "WebhookLinks",
    "WebhookVerificationError",
    "verify_webhook",
    "webhook_signing_key",
]

WEBHOOK_TOLERANCE = datetime.timedelta(minutes=5)
"""How far ``webhook-timestamp`` may be from now, either way: the five minutes the Standard
Webhooks libraries hold to, beyond which a delivery is refused as a replay."""

WEBHOOK_ID_HEADER = "webhook-id"
WEBHOOK_TIMESTAMP_HEADER = "webhook-timestamp"
WEBHOOK_SIGNATURE_HEADER = "webhook-signature"
LEGACY_SIGNATURE_HEADER = "X-Costfluent-Signature"

_SECRET_PREFIX = "whsec_"
_SIGNATURE_V1 = "v1,"
_LEGACY_PREFIX = "sha256="
# The form the Standard Webhooks libraries decode a secret from: standard base64 with its padding.
# A secret in another form, an older Costfluent secret's URL-safe text or one a customer chose, is
# keyed by its own bytes, as Costfluent signs it.
_PADDED_BASE64 = re.compile(r"(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?")


class WebhookLinks(TypedDict):
    """Where a delivery's event opens: ``console``, its page in the Costfluent console, and
    ``api``, the Public API route that reads its object, ``None`` where no route does."""

    console: str
    api: str | None


class WebhookEvent(TypedDict):
    """The body of a webhook delivery. ``data`` holds the event's own fields, which depend on
    ``event_type``, as the webhooks page documents for each type."""

    event_type: str
    schema_version: int
    subject: str
    content: str
    html_content: str
    timestamp: str
    app_id: str
    delivery_id: str | None
    event_id: str | None
    occurred_at: str
    test: bool
    data: dict[str, Any]
    links: WebhookLinks


class WebhookVerificationError(Exception):
    """A delivery :func:`verify_webhook` refused; ``code`` says why.

    ``missing_signature``: neither signature header. ``missing_header``: ``webhook-signature``
    without ``webhook-id`` or ``webhook-timestamp``. ``invalid_timestamp``: not whole Unix seconds.
    ``timestamp_out_of_tolerance``: more than :data:`WEBHOOK_TOLERANCE` from now.
    ``signature_mismatch``: no signature matches the secret, or the body was changed.
    ``invalid_body``: the signature matched, but the body is not a JSON object.
    """

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


def verify_webhook(
    body: bytes | str,
    headers: Mapping[str, str],
    secret: str,
    *,
    now: datetime.datetime | None = None,
) -> WebhookEvent:
    """Check that a webhook delivery came from Costfluent and return its body.

    Pass the request body exactly as received, before any JSON decoding, the request's headers in
    any case, and the webhook's signing secret as Costfluent showed it. Every signature
    ``webhook-signature`` carries is checked, so a delivery signed during a secret rotation verifies
    with either secret, and one whose ``webhook-timestamp`` is more than :data:`WEBHOOK_TOLERANCE`
    from ``now`` is refused. A delivery without that header is checked against the legacy
    ``X-Costfluent-Signature`` instead.

    :raises WebhookVerificationError: the delivery is not one Costfluent signed with this secret.
    """
    raw = body.encode() if isinstance(body, str) else body
    lowered = {name.lower(): value for name, value in headers.items()}
    _verify_signature(raw, lowered, secret, now or datetime.datetime.now(datetime.UTC))
    try:
        event: WebhookEvent = json.loads(raw)
    except ValueError as error:
        raise WebhookVerificationError("invalid_body", f"the body is not a webhook event: {error}") from error
    if not isinstance(event, dict):
        raise WebhookVerificationError("invalid_body", "the body is not a webhook event")
    return event


def webhook_signing_key(secret: str) -> bytes:
    """The key ``webhook-signature`` is signed with for ``secret``: the decoded bytes when the
    secret is ``whsec_`` followed by padded standard base64, the form a Standard Webhooks library
    takes as given, and the secret's own bytes otherwise. Pass it to a library's raw-key mode to
    verify a secret in another form there."""
    encoded = secret.removeprefix(_SECRET_PREFIX)
    if encoded != secret and encoded and _PADDED_BASE64.fullmatch(encoded):
        try:
            decoded = base64.b64decode(encoded, validate=True)
        except binascii.Error:
            decoded = b""
        if decoded:
            return decoded
    return secret.encode()


def _verify_signature(body: bytes, headers: Mapping[str, str], secret: str, now: datetime.datetime) -> None:
    signatures = headers.get(WEBHOOK_SIGNATURE_HEADER, "")
    if not signatures:
        legacy = headers.get(LEGACY_SIGNATURE_HEADER.lower(), "")
        if not legacy:
            raise WebhookVerificationError("missing_signature", "the request carries no signature")
        _verify_legacy(body, legacy, secret)
        return

    message_id = headers.get(WEBHOOK_ID_HEADER, "")
    timestamp = headers.get(WEBHOOK_TIMESTAMP_HEADER, "")
    if not message_id or not timestamp:
        raise WebhookVerificationError(
            "missing_header", "webhook-signature came without webhook-id or webhook-timestamp"
        )
    if not re.fullmatch(r"-?[0-9]+", timestamp):
        raise WebhookVerificationError("invalid_timestamp", "webhook-timestamp is not whole Unix seconds")
    sent = datetime.datetime.fromtimestamp(int(timestamp), datetime.UTC)
    if abs(now - sent) > WEBHOOK_TOLERANCE:
        raise WebhookVerificationError("timestamp_out_of_tolerance", "webhook-timestamp is too far from now")

    signed = message_id.encode() + b"." + timestamp.encode() + b"." + body
    expected = hmac.new(webhook_signing_key(secret), signed, hashlib.sha256).digest()
    for entry in signatures.split():
        if not entry.startswith(_SIGNATURE_V1):
            continue
        try:
            actual = base64.b64decode(entry[len(_SIGNATURE_V1) :], validate=True)
        except binascii.Error:
            continue
        if hmac.compare_digest(actual, expected):
            return
    raise WebhookVerificationError("signature_mismatch", "no signature matches the secret")


def _verify_legacy(body: bytes, signature: str, secret: str) -> None:
    value = signature.strip()
    if not value.startswith(_LEGACY_PREFIX):
        raise WebhookVerificationError("signature_mismatch", "X-Costfluent-Signature is not sha256=<hex>")
    try:
        actual = bytes.fromhex(value[len(_LEGACY_PREFIX) :])
    except ValueError as error:
        raise WebhookVerificationError("signature_mismatch", "X-Costfluent-Signature is not sha256=<hex>") from error
    expected = hmac.new(secret.encode(), body, hashlib.sha256).digest()
    if not hmac.compare_digest(actual, expected):
        raise WebhookVerificationError("signature_mismatch", "X-Costfluent-Signature does not match the secret")
