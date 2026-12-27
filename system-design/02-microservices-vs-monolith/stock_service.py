from flask import Flask

app = Flask(__name__)
stock = {"pizza": 5}


@app.post("/take/<product>")
def take(product):
    stock[product] -= 1
    return {"left": stock[product]}


if __name__ == "__main__":
    app.run(port=5001)
