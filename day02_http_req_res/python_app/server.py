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


async def read_json_body(receive) -> dict:
    chunks = []
    while True:
        event = await receive()
        chunks.append(event.get("body", b""))
        if not event.get("more_body", False):
            break
    raw_body = b"".join(chunks).decode("utf-8")
    return json.loads(raw_body)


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
        data = await read_json_body(receive)

        new_product = {
            "id": len(PRODUCTS) + 1,
            "name": data["name"],
            "category": data.get("category", "general"),
            "price": float(data["price"]),
        }
        PRODUCTS.append(new_product)

        await send_json(send, 201, {"success": True, "data": new_product})
        return

    await send_json(send, 404, {"success": False, "error": "Not Found"})
