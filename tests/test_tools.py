"""Unit tests for tools.py without any LLM."""

from pathlib import Path
import pytest

from seed import seed_database
from tools import (
    cancel_order,
    confirm_order,
    get_reviews,
    prepare_order,
    search_products,
)


@pytest.fixture()
def test_db(tmp_path: Path) -> Path:
    """Create a fresh seeded SQLite database for each test."""
    db_file = tmp_path / "test_shop.db"
    seed_database(db_file)
    return db_file


def test_organic_honey_under_20_high_rating(test_db: Path) -> None:
    res = search_products(
        category="honey",
        max_price=20.0,
        min_rating=4.5,
        organic=True,
        sort_by="rating",
        db_path=test_db,
    )
    assert res["count"] >= 3
    for p in res["products"]:
        assert p["category"] == "honey"
        assert p["is_organic"] == 1
        assert p["price"] <= 20.0
        assert p["rating"] >= 4.5


def test_cheapest_dairy_free_milk(test_db: Path) -> None:
    res = search_products(
        category="milk alternatives",
        dairy_free=True,
        sort_by="price",
        db_path=test_db,
    )
    assert res["count"] == 5
    prices = [p["price"] for p in res["products"]]
    assert prices == sorted(prices)
    assert all(p["is_dairy_free"] == 1 for p in res["products"])


def test_nonexistent_product_search(test_db: Path) -> None:
    res = search_products(query="unicorn_truffle_butter_xyz", db_path=test_db)
    assert res["count"] == 0
    assert res["products"] == []


def test_get_reviews_manuka(test_db: Path) -> None:
    search_res = search_products(query="Manuka", db_path=test_db)
    assert search_res["count"] == 1
    manuka_id = search_res["products"][0]["id"]

    rev_res = get_reviews(manuka_id, db_path=test_db)
    assert len(rev_res["reviews"]) == 5
    assert rev_res["average_rating"] >= 4.5


def test_prepare_confirm_and_cancel_order(test_db: Path) -> None:
    search_res = search_products(category="snacks", db_path=test_db)
    product_id = search_res["products"][0]["id"]

    # Prepare order
    order = prepare_order(product_id, quantity=2, db_path=test_db)
    assert order["status"] == "pending"
    assert order["quantity"] == 2
    assert order["total"] == round(order["unit_price"] * 2, 2)

    # Confirm order
    confirmed = confirm_order(order["order_id"], db_path=test_db)
    assert confirmed["status"] == "confirmed"

    # Cannot cancel after confirming
    err = cancel_order(order["order_id"], db_path=test_db)
    assert "error" in err

    # Prepare another and cancel it
    order2 = prepare_order(product_id, quantity=1, db_path=test_db)
    cancelled = cancel_order(order2["order_id"], db_path=test_db)
    assert cancelled["status"] == "cancelled"


def test_prepare_order_invalid_quantity(test_db: Path) -> None:
    res = prepare_order(1, quantity=11, db_path=test_db)
    assert "error" in res
