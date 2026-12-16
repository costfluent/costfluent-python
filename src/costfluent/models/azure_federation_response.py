from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AzureFederationResponse")


@_attrs_define
class AzureFederationResponse:
    """
    Attributes:
        issuer (str):
        subject (str):
        audience (str):
    """

    issuer: str
    subject: str
    audience: str

    def to_dict(self) -> dict[str, Any]:
        issuer = self.issuer

        subject = self.subject

        audience = self.audience

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "issuer": issuer,
                "subject": subject,
                "audience": audience,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        issuer = d.pop("issuer")

        subject = d.pop("subject")

        audience = d.pop("audience")

        azure_federation_response = cls(
            issuer=issuer,
            subject=subject,
            audience=audience,
        )

        return azure_federation_response
