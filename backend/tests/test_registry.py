from registry import Product


def test_product_from_row_cleans_values():
    product = Product.from_row(
        {
            "product_id": 91,
            "product_name": "Flu-Cof Tablets##",
            "NAFDAC": "B4-4561",
            "strength": "325 mg",
            "pack_size": "1 x 4&#039;s",
            "status": "Active",
            "manufacturer": {"name": "Acme"},
            "applicant": {"name": "Acme Ltd"},
            "form": {"name": "Tablet"},
            "composition": "Acetaminophen",
        }
    )

    assert product.name == "Flu-Cof Tablets"
    assert product.nafdac_number == "B4-4561"
    assert product.manufacturer == "Acme"
    assert product.applicant == "Acme Ltd"
    assert product.form == "Tablet"
    assert product.pack_size == "1 x 4's"


def test_product_falls_back_to_applicant_for_manufacturer():
    product = Product.from_row(
        {
            "product_name": "Flu-Cof Tablets",
            "NAFDAC": "B4-4561",
            "applicant": {"name": "Vixa Pharmaceutical Company Limited"},
        }
    )

    assert product.manufacturer == "Vixa Pharmaceutical Company Limited"
    assert product.applicant == "Vixa Pharmaceutical Company Limited"
