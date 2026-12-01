from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import date
from enum import Enum

from registry import GreenbookClient, Product


class Verdict(str, Enum):
    REGISTERED = "registered"
    NOT_FOUND = "not_found"
    SUSPICIOUS = "suspicious"


@dataclass
class VerificationResult:
    verdict: Verdict
    reasons: list[str]
    product: dict | None = None
    candidate_count: int = 0

    def to_dict(self) -> dict:
        return {
            "verdict": self.verdict.value,
            "reasons": self.reasons,
            "product": self.product,
            "candidate_count": self.candidate_count,
        }


def verify(
    client: GreenbookClient,
    query: str,
    label: dict | None = None,
) -> VerificationResult:
    products = client.search(query)

    if not products:
        return VerificationResult(
            verdict=Verdict.NOT_FOUND,
            reasons=["No matching record was found in the NAFDAC Greenbook."],
        )

    product = products[0]
    reasons = [f"Found NAFDAC record {product.nafdac_number} for {product.name}."]
    warnings = _check_label(product, label or {})

    if warnings:
        return VerificationResult(
            verdict=Verdict.SUSPICIOUS,
            reasons=reasons + warnings,
            product=asdict(product),
            candidate_count=len(products),
        )

    return VerificationResult(
        verdict=Verdict.REGISTERED,
        reasons=reasons,
        product=asdict(product),
        candidate_count=len(products),
    )


def _check_label(product: Product, label: dict) -> list[str]:
    warnings: list[str] = []

    if product.status and product.status.lower() != "active":
        warnings.append(f"The NAFDAC record status is {product.status!r}, not 'Active'.")

    expiry = label.get("expiry_date")
    if expiry and _is_expired(str(expiry)):
        warnings.append(f"The pack expiry date ({expiry}) has passed.")

    checks = (
        ("product_name", "name"),
        ("manufacturer", "manufacturer"),
        ("strength", "strength"),
    )
    for label_key, product_field in checks:
        claimed = _normalise(label.get(label_key))
        known = _normalise(getattr(product, product_field))
        if claimed and known and claimed not in known and known not in claimed:
            warnings.append(
                f"The label {label_key} {label.get(label_key)!r} does not match the "
                f"registry value {getattr(product, product_field)!r}."
            )

    return warnings


def _is_expired(value: str) -> bool:
    try:
        return date.fromisoformat(value) < date.today()
    except ValueError:
        return False


def _normalise(value: str | None) -> str:
    if not value:
        return ""
    return " ".join(str(value).lower().split())
