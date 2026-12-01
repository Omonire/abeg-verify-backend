from __future__ import annotations

import html
from dataclasses import dataclass

import requests


class RegistryError(Exception):
    """Raised when the NAFDAC Greenbook cannot be queried."""


@dataclass
class Product:
    product_id: int | None
    name: str
    nafdac_number: str
    manufacturer: str | None
    applicant: str | None
    strength: str | None
    form: str | None
    pack_size: str | None
    status: str | None
    approval_date: str | None
    expiry_date: str | None
    composition: str | None

    @classmethod
    def from_row(cls, row: dict) -> "Product":
        manufacturer = row.get("manufacturer") or {}
        applicant = row.get("applicant") or {}
        form = row.get("form") or {}

        return cls(
            product_id=row.get("product_id"),
            name=_clean(row.get("product_name")),
            nafdac_number=row.get("NAFDAC") or "",
            manufacturer=manufacturer.get("name") or applicant.get("name"),
            applicant=applicant.get("name"),
            strength=row.get("strength"),
            form=form.get("name"),
            pack_size=_clean(row.get("pack_size")),
            status=row.get("status"),
            approval_date=row.get("approval_date"),
            expiry_date=row.get("expiry_date"),
            composition=row.get("composition"),
        )


class GreenbookClient:
    """Thin client for the NAFDAC Greenbook DataTables JSON endpoint."""

    def __init__(self, base_url: str, timeout: float = 15.0) -> None:
        self.base_url = base_url
        self.timeout = timeout

    def search(
        self,
        query: str,
        limit: int = 10,
        ingredient: str | None = None,
    ) -> list[Product]:
        params = {
            "draw": 1,
            "start": 0,
            "length": limit,
            "search[value]": query,
        }
        if ingredient:
            params["search_ingredient"] = ingredient

        headers = {
            "Accept": "application/json",
            "X-Requested-With": "XMLHttpRequest",
            "User-Agent": "AbegVerify/1.0 (+https://github.com/Omonire/abeg-verify-backend)",
        }

        try:
            response = requests.get(
                self.base_url,
                params=params,
                headers=headers,
                timeout=self.timeout,
            )
            response.raise_for_status()
            payload = response.json()
        except (requests.RequestException, ValueError) as exc:
            raise RegistryError(f"NAFDAC Greenbook request failed: {exc}") from exc

        rows = payload.get("data") or []
        return [Product.from_row(row) for row in rows]


def _clean(value: str | None) -> str:
    if not value:
        return ""
    return html.unescape(str(value)).replace("#", "").replace("*", "").strip()
