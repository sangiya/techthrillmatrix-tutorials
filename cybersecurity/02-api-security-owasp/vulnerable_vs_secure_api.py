"""Authorized local API security lab comparing vulnerable BOLA/IDOR vs secured endpoints."""
from __future__ import annotations

from fastapi import Depends, FastAPI, Header, HTTPException, status


SYNTHETIC_ORDERS = {
    101: {"order_id": 101, "owner": "alice", "item": "Cloud Sandbox Credits", "amount_usd": 49},
    102: {"order_id": 102, "owner": "bob", "item": "Kubernetes Lab Pass", "amount_usd": 79},
}

SYNTHETIC_TOKENS = {
    "token-alice-demo": "alice",
    "token-bob-demo": "bob",
}


def get_current_user(x_demo_token: str | None = Header(default=None)) -> str:
    if not x_demo_token or x_demo_token not in SYNTHETIC_TOKENS:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing or invalid token")
    return SYNTHETIC_TOKENS[x_demo_token]


def get_order_secure_handler(order_id: int, current_user: str) -> dict:
    """SECURE: enforces object-level ownership check before returning order data."""
    order = SYNTHETIC_ORDERS.get(order_id)
    if not order or order["owner"] != current_user:
        raise HTTPException(status_code=403, detail="Forbidden: not authorized for this resource")
    return order


def create_app() -> FastAPI:
    app = FastAPI(title="TechThrillMatrix API Security Lab")

    @app.get("/secure/orders/{order_id}")
    def get_order_secure(order_id: int, current_user: str = Depends(get_current_user)):
        return get_order_secure_handler(order_id, current_user)

    return app


if __name__ == "__main__":
    user = get_current_user("token-alice-demo")
    print("Authorized order owner:", get_order_secure_handler(101, user)["owner"])
