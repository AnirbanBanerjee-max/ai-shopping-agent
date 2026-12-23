"""Tool functions for searching products, reading reviews, and placing demo orders."""

from pathlib import Path
from typing import Any

from db import DB_PATH, get_connection, rows_to_dicts


def search_products(
    query: str | None = None,
    category: str | None = None,
    max_price: float | None = None,
    min_rating: float | None = None,
    organic: bool | None = None,
    dairy_free: bool | None = None,
    sort_by: str | None = None,
    db_path: Path | str = DB_PATH,
) -> dict[str, Any]:
    """Search the product catalog with optional filters and return up to 5 products."""
    sql = "SELECT id, name, category, price, rating, is_organic, is_dairy_free, description FROM products WHERE 1=1"
    params: list[Any] = []

    if query:
        sql += " AND (LOWER(name) LIKE ? OR LOWER(description) LIKE ?)"
        like_q = f"%{query.strip().lower()}%"
        params.extend([like_q, like_q])

    if category:
        sql += " AND LOWER(category) = ?"
        params.append(category.strip().lower())

    if max_price is not None:
        sql += " AND price <= ?"
        params.append(float(max_price))

    if min_rating is not None:
        sql += " AND rating >= ?"
        params.append(float(min_rating))

    if organic is not None:
        sql += " AND is_organic = ?"
        params.append(1 if organic else 0)

    if dairy_free is not None:
        sql += " AND is_dairy_free = ?"
        params.append(1 if dairy_free else 0)

    if sort_by == "price":
        sql += " ORDER BY price ASC, rating DESC"
    elif sort_by == "rating":
        sql += " ORDER BY rating DESC, price ASC"
    else:
        sql += " ORDER BY id ASC"

    sql += " LIMIT 5"

    with get_connection(db_path) as conn:
        rows = conn.execute(sql, params).fetchall()

    products = rows_to_dicts(rows)
    return {"products": products, "count": len(products)}


def get_reviews(
    product_id: int,
    db_path: Path | str = DB_PATH,
) -> dict[str, Any]:
    """Return all reviews and the average rating for a given product_id."""
    with get_connection(db_path) as conn:
        product = conn.execute(
            "SELECT id, name, rating FROM products WHERE id = ?",
            (int(product_id),),
        ).fetchone()

        if product is None:
            return {"error": f"Product with id {product_id} not found."}

        rows = conn.execute(
            "SELECT id, rating, text FROM reviews WHERE product_id = ? ORDER BY id ASC",
            (int(product_id),),
        ).fetchall()

    reviews = rows_to_dicts(rows)
    avg_rating = (
        round(sum(r["rating"] for r in reviews) / len(reviews), 2)
        if reviews
        else float(product["rating"])
    )
    return {
        "product_id": product["id"],
        "product_name": product["name"],
        "average_rating": avg_rating,
        "reviews": reviews,
    }


def prepare_order(
    product_id: int,
    quantity: int = 1,
    db_path: Path | str = DB_PATH,
) -> dict[str, Any]:
    """Create a pending demo order for 1 to 10 units of a product."""
    qty = int(quantity)
    if qty < 1 or qty > 10:
        return {"error": "Quantity must be between 1 and 10."}

    with get_connection(db_path) as conn:
        product = conn.execute(
            "SELECT id, name, price FROM products WHERE id = ?",
            (int(product_id),),
        ).fetchone()

        if product is None:
            return {"error": f"Product with id {product_id} not found."}

        total = round(float(product["price"]) * qty, 2)
        cursor = conn.execute(
            "INSERT INTO orders (product_id, quantity, total, status) VALUES (?, ?, ?, 'pending')",
            (product["id"], qty, total),
        )
        order_id = cursor.lastrowid

    return {
        "order_id": order_id,
        "product_id": product["id"],
        "product_name": product["name"],
        "quantity": qty,
        "unit_price": float(product["price"]),
        "total": total,
        "status": "pending",
    }


def confirm_order(order_id: int, db_path: Path | str = DB_PATH) -> dict[str, Any]:
    """Confirm a pending demo order (UI button only, not for LLM)."""
    with get_connection(db_path) as conn:
        order = conn.execute(
            "SELECT id, status FROM orders WHERE id = ?",
            (int(order_id),),
        ).fetchone()
        if order is None:
            return {"error": f"Order {order_id} not found."}
        if order["status"] != "pending":
            return {"error": f"Order {order_id} is already {order['status']}."}

        conn.execute("UPDATE orders SET status = 'confirmed' WHERE id = ?", (int(order_id),))

    return {"order_id": int(order_id), "status": "confirmed"}


def cancel_order(order_id: int, db_path: Path | str = DB_PATH) -> dict[str, Any]:
    """Cancel a pending demo order (UI button only, not for LLM)."""
    with get_connection(db_path) as conn:
        order = conn.execute(
            "SELECT id, status FROM orders WHERE id = ?",
            (int(order_id),),
        ).fetchone()
        if order is None:
            return {"error": f"Order {order_id} not found."}
        if order["status"] != "pending":
            return {"error": f"Order {order_id} is already {order['status']}."}

        conn.execute("UPDATE orders SET status = 'cancelled' WHERE id = ?", (int(order_id),))

    return {"order_id": int(order_id), "status": "cancelled"}
