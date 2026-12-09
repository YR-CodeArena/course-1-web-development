import httpx

def filter_by_price(items: list[dict], min_price: float):
    products: list[dict] = []
    for i in items:
        if i["price"] > min_price:
            products.append(i)
    return products


def main() -> None:
    response = httpx.get("http://127.0.0.1:8002/products", timeout=10.0)
    response.raise_for_status()

    payload = response.json()
    all_products: list[dict] = payload["data"]
    expensive = filter_by_price(all_products, min_price=50.0)

    print("ID  | Title                               | Price")
    print("----+-------------------------------------+---------")
    for item in expensive:
        item_id = str(item["id"]).ljust(3)
        title = item["name"][:35].ljust(35)
        price = f"${item['price']:,.2f}".rjust(8)
        print(f"{item_id} | {title} | {price}")

    print(f"\nTotal items over $50: {len(expensive)}")

if __name__ == "__main__":
    main()
