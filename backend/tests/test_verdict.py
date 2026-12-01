from registry import Product
from verdict import Verdict, verify


class FakeClient:
    def __init__(self, products):
        self.products = products

    def search(self, query, limit=10, ingredient=None):
        return self.products


def _product(**overrides):
    data = {
        "product_id": 1,
        "name": "Flu-Cof Tablets",
        "nafdac_number": "B4-4561",
        "manufacturer": "Acme",
        "applicant": "Acme Ltd",
        "strength": "325 mg",
        "form": "Tablet",
        "pack_size": "1 x 4's",
        "status": "Active",
        "approval_date": "2021-12-02",
        "expiry_date": "2099-12-01",
        "composition": "Acetaminophen",
    }
    data.update(overrides)
    return Product(**data)


def test_not_found():
    result = verify(FakeClient([]), "unknown")

    assert result.verdict == Verdict.NOT_FOUND


def test_registered_when_record_matches():
    result = verify(FakeClient([_product()]), "B4-4561")

    assert result.verdict == Verdict.REGISTERED


def test_suspicious_when_pack_is_expired():
    result = verify(
        FakeClient([_product()]),
        "B4-4561",
        label={"expiry_date": "2020-01-01"},
    )

    assert result.verdict == Verdict.SUSPICIOUS
    assert any("expiry" in reason.lower() for reason in result.reasons)


def test_suspicious_when_manufacturer_mismatches():
    result = verify(
        FakeClient([_product()]),
        "B4-4561",
        label={"manufacturer": "Other Labs"},
    )

    assert result.verdict == Verdict.SUSPICIOUS
