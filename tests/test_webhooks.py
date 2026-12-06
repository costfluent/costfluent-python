import datetime
import hashlib
import hmac
import json
import pathlib
import unittest

from costfluent.webhooks import (
    LEGACY_SIGNATURE_HEADER,
    WEBHOOK_TOLERANCE,
    WebhookVerificationError,
    verify_webhook,
    webhook_signing_key,
)

# The Go SDK's vectors (costfluent/testdata/webhook-vectors.json in costfluent-go), copied here
# unchanged: the TypeScript client and the n8n trigger verify the same cases. A case's secret is its
# secretPrefix and secret joined, as the file never holds a whole whsec_ secret (its _comment says why).
VECTORS = json.loads((pathlib.Path(__file__).parent / "webhook-vectors.json").read_text(encoding="utf-8"))
for _case in VECTORS["cases"]:
    _case["secret"] = _case.pop("secretPrefix", "") + _case["secret"]
LIBRARY_FORM = "a secret in the library form, keyed by its decoded bytes"


def at(seconds: int) -> datetime.datetime:
    return datetime.datetime.fromtimestamp(seconds, datetime.UTC)


class VerifyWebhookTests(unittest.TestCase):
    def test_shared_vectors_accept_or_refuse_each_as_stated(self) -> None:
        self.assertEqual(datetime.timedelta(seconds=VECTORS["toleranceSeconds"]), WEBHOOK_TOLERANCE)
        for case in VECTORS["cases"]:
            with self.subTest(case["name"]):
                body = case["body"].encode()
                now = at(case["now"])
                if case["valid"]:
                    self.assertIsInstance(verify_webhook(body, case["headers"], case["secret"], now=now), dict)
                else:
                    with self.assertRaises(WebhookVerificationError) as refused:
                        verify_webhook(body, case["headers"], case["secret"], now=now)
                    self.assertEqual(case["error"], refused.exception.code)

    def test_a_delivery_returns_its_envelope(self) -> None:
        case = next(c for c in VECTORS["cases"] if c["name"] == LIBRARY_FORM)
        event = verify_webhook(case["body"], case["headers"], case["secret"], now=at(case["now"]))
        self.assertEqual("budget_alert", event["event_type"])
        self.assertEqual(case["headers"]["webhook-id"], event["delivery_id"])
        self.assertEqual("bud_7Lm2Qx9Rt4Vw6Yz8Ab1Cd3", event["data"]["budget_id"])

    def test_an_event_delivery_returns_its_event_id(self) -> None:
        body = b'{"event_type":"budget_alert","delivery_id":"delivery-1","event_id":"evt_fioMX0Gdg0um4nHE2LMPlQ","data":{}}'
        signature = "sha256=" + hmac.new(b"s", body, hashlib.sha256).hexdigest()
        event = verify_webhook(body, {LEGACY_SIGNATURE_HEADER: signature}, "s")
        self.assertEqual("evt_fioMX0Gdg0um4nHE2LMPlQ", event["event_id"])

    def test_an_event_with_links_returns_them(self) -> None:
        body = (
            b'{"event_type":"budget_alert","test":true,"data":{},"links":{"console":"https://app.costfluent.com/budgets/bud_1",'
            b'"api":"https://api.costfluent.com/v1/budgets/bud_1"}}'
        )
        signature = "sha256=" + hmac.new(b"s", body, hashlib.sha256).hexdigest()
        event = verify_webhook(body, {LEGACY_SIGNATURE_HEADER: signature}, "s")
        self.assertEqual(
            {
                "console": "https://app.costfluent.com/budgets/bud_1",
                "api": "https://api.costfluent.com/v1/budgets/bud_1",
            },
            event["links"],
        )
        self.assertIs(True, event["test"])

    def test_a_signed_body_that_is_no_event_is_refused(self) -> None:
        for body in (b"[]", b"not json"):
            with self.subTest(body):
                signature = "sha256=" + hmac.new(b"s", body, hashlib.sha256).hexdigest()
                with self.assertRaises(WebhookVerificationError) as refused:
                    verify_webhook(body, {LEGACY_SIGNATURE_HEADER: signature}, "s")
                self.assertEqual("invalid_body", refused.exception.code)

    def test_a_malformed_legacy_signature_is_refused(self) -> None:
        for signature in ("md5=00", "sha256=zz"):
            with self.subTest(signature), self.assertRaises(WebhookVerificationError) as refused:
                verify_webhook(b"{}", {LEGACY_SIGNATURE_HEADER: signature}, "s")
            self.assertEqual("signature_mismatch", refused.exception.code)

    def test_the_clock_is_now_by_default(self) -> None:
        headers = {"webhook-id": "msg", "webhook-timestamp": "1", "webhook-signature": "v1,AAAA"}
        with self.assertRaises(WebhookVerificationError) as refused:
            verify_webhook(b"{}", headers, "s")
        self.assertEqual("timestamp_out_of_tolerance", refused.exception.code)

    def test_each_secret_form_is_keyed_as_the_libraries_key_it(self) -> None:
        cases = {
            "whsec_dGVzdA==": b"test",
            "whsec_dGVzdA": b"whsec_dGVzdA",
            "whsec_dGVz-A==": b"whsec_dGVz-A==",
            "whsec_": b"whsec_",
            "whsec_dGVzdA==\n": b"whsec_dGVzdA==\n",
            "free text": b"free text",
        }
        for secret, key in cases.items():
            with self.subTest(secret):
                self.assertEqual(key, webhook_signing_key(secret))
