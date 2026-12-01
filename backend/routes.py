from __future__ import annotations

from dataclasses import asdict

from flask import Blueprint, current_app, jsonify, request

from registry import GreenbookClient, RegistryError
from verdict import verify

api = Blueprint("api", __name__)


def _client() -> GreenbookClient:
    return GreenbookClient(
        base_url=current_app.config["NAFDAC_BASE_URL"],
        timeout=current_app.config["NAFDAC_TIMEOUT"],
    )


@api.get("/")
def index():
    return jsonify(
        service="abeg-verify-api",
        message="Photo in, NAFDAC-verified verdict out.",
        endpoints=["/health", "/api/registry/search?q=", "/api/verify"],
    )


@api.get("/health")
def health():
    return jsonify(ok=True, service="abeg-verify-api")


@api.get("/api/registry/search")
def registry_search():
    query = (request.args.get("q") or "").strip()
    if not query:
        return jsonify(error="Query parameter 'q' is required."), 400

    try:
        limit = int(request.args.get("limit", 10))
    except ValueError:
        return jsonify(error="'limit' must be an integer."), 400

    limit = max(1, min(limit, current_app.config["NAFDAC_MAX_RESULTS"]))

    try:
        products = _client().search(query, limit=limit)
    except RegistryError as exc:
        return jsonify(error=str(exc)), 502

    return jsonify(
        query=query,
        count=len(products),
        products=[asdict(product) for product in products],
    )


@api.post("/api/verify")
def verify_product():
    payload = request.get_json(silent=True) or {}
    query = (payload.get("nafdac_number") or payload.get("product_name") or "").strip()
    if not query:
        return jsonify(error="Provide 'nafdac_number' or 'product_name'."), 400

    try:
        result = verify(_client(), query, payload.get("label"))
    except RegistryError as exc:
        return jsonify(error=str(exc)), 502

    return jsonify(result.to_dict())
