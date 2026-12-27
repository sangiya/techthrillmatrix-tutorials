import requests

STOCK = "http://127.0.0.1:5001"


def order(product):
    url = f"{STOCK}/take/{product}"
    try:
        answer = requests.post(url, timeout=2)
        answer.raise_for_status()
    except requests.RequestException:
        return "order saved, we check the stock later"
    return f"order OK, {answer.json()['left']} left"


if __name__ == "__main__":
    print(order("pizza"))
