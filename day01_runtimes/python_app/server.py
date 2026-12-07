import asyncio
import json

async def app(scope, receive, send):
    if scope["type"] != "http":
        return

    path = scope["path"]

    if path == "/health":
        status = 200
        payload = {"ok": True}
    elif path == "/delay":
        await asyncio.sleep(1.5)
        status = 200
        payload = {
            "ok" : True,
            "runtime": "python-asgi",
            "delayed_seconds": 1.5,
        }
    else:
        stauts = 404
        payload = {"error": "Not Found"}

    body = json.dumps(payload).encode("utf-8")

    await send({
        "type": "http.response.start",
        "status": status,
        "headers": [
            (b"content-type", b"application/json"),
        ],
    })

    await send({
        "type": "http.response.body",
        "body": body,
    })
    