# import json
# from urllib.parse import parse_qs

# PRODUCTS = [
#     {"id": 1, "name": "Clean Code", "category": "books", "price": 35.00},
#     {"id": 2, "name": "Designing Data-Intensive Applications", "category": "books", "price": 45.00},
#     {"id": 3, "name": "Mechanical Keyboard", "category": "electronics", "price": 120.00},
#     {"id": 4, "name": "USB-C Hub", "category": "electronics", "price": 40.00},
#     {"id": 5, "name": "The Pragmatic Programmer", "category": "books", "price": 42.00},
# ]

# async def send_json(send, status: int, payload: dict):
#     body = json.dumps(payload).encode("utf-8")
#     await send({
#         "type": "http.response.start",
#         "status": status,
#         "headers": [(b"content-type", b"application/json")],
#     })
#     await send({
#         "type": "http.response.body",
#         "body": body,
#     })

# async def app(scope, receive, send):
#     if scope["type"] != "http":
#         return

#     method = scope["method"]
#     path = scope["path"]

#     if method == "GET" and path == "/products":
#         raw_qs = scope.get("query_string", b"").decode("utf-8")
#         query_params = parse_qs(raw_qs)
#         category = query_params.get("category", [None]) [0]

#         results = PRODUCTS
#         if category:
#             results = [p for p in PRODUCTS if p["category"].lower() == category.lower()]

#         await send_json(send, 200, {"success": True, "count": len(results), "data": results})
#         return

#     if method == "POST" and path == "/products":
#             raw_qs = scope.get("query_string", b"").decode("utf-8")
#             query_params = parse_qs(raw_qs)
#             category = query_params.get("category", [None]) [0]

#             print("No category was entered.")
#             if category:
#                 results = [p for p in PRODUCTS if p["category"].lower() == category.lower()]
#                 results = results.append(PRODUCTS.append({"id": len(PRODUCTS) + 1, "name": query_params.get("name"), "category":query_params.get("category"), "price": query_params.get("price")}))

#             await send_json(send, 201, {"success": True, "count": len(results), "data": results})
#             return
#     await send_json(send, 404, {"success": False, "error": "Not Found"})

import json
from urllib.parse import parse_qs

PRODUCTS = [
    {"id": 1, "name": "Clean Code", "category": "books", "price": 35.00},
    {"id": 2, "name": "Designing Data-Intensive Applications", "category": "books", "price": 45.00},
    {"id": 3, "name": "Mechanical Keyboard", "category": "electronics", "price": 120.00},
    {"id": 4, "name": "USB-C Hub", "category": "electronics", "price": 40.00},
    {"id": 5, "name": "The Pragmatic Programmer", "category": "books", "price": 42.00},
]


async def send_json(send, status: int, payload: dict):
    body = json.dumps(payload).encode("utf-8")
    await send({
        "type": "http.response.start",
        "status": status,
        "headers": [(b"content-type", b"application/json")],
    })
    await send({
        "type": "http.response.body",
        "body": body,
    })


async def read_raw_body(receive) -> str:
    chunks = []
    while True:
        event = await receive()
        chunks.append(event.get("body", b""))
        if not event.get("more_body", False):
            break
    return b"".join(chunks).decode("utf-8")


async def app(scope, receive, send):
    if scope["type"] != "http":
        return

    method = scope["method"]
    path = scope["path"]

    if method == "GET" and path == "/products":
        raw_qs = scope.get("query_string", b"").decode("utf-8")
        query_params = parse_qs(raw_qs)
        category = query_params.get("category", [None])[0]

        results = PRODUCTS
        if category:
            results = [p for p in PRODUCTS if p["category"].lower() == category.lower()]

        await send_json(send, 200, {"success": True, "count": len(results), "data": results})
        return

    if method == "POST" and path == "/products":
        headers = dict(scope.get("headers", []))
        content_type = headers.get(b"content-type", b"").decode("utf-8")
        if "application/json" not in content_type.lower():
            await send_json(send, 400, {"success": False, "error": "Content-Type must be application/json"})
            return

        try:
            raw_body = await read_raw_body(receive)
            data = json.loads(raw_body)
            if not isinstance(data, dict):
                raise ValueError("Payload must be a JSON object")
        except (json.JSONDecodeError, UnicodeDecodeError, ValueError):
            await send_json(send, 400, {"success": False, "error": "Invalid JSON payload"})
            return

        name = data.get("name")
        price = data.get("price")

        if not isinstance(name, str) or not name.strip():
            await send_json(send, 400, {"success": False, "error": "Field 'name' is required"})
            return

        if not isinstance(price, (int, float)) or isinstance(price, bool) or price <= 0:
            await send_json(send, 400, {"success": False, "error": "Field 'price' must be a positive number"})
            return
            
        new_product = {
            "id": len(PRODUCTS) + 1,
            "name": name.strip(),
            "category": str(data.get("category", "general")).strip() or "general",
            "price": float(price),
        }
        PRODUCTS.append(new_product)

        await send_json(send, 201, {"success": True, "data": new_product})
        return

    await send_json(send, 404, {"success": False, "error": "Not Found"})
