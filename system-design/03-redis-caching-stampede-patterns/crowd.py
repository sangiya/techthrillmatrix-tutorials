import time
from concurrent.futures import ThreadPoolExecutor

import shop
from lock import get_with_lock

questions = []


def count(product):
    questions.append(product)
    time.sleep(0.2)
    return {"name": product, "price": 5}


def crowd(get):
    questions.clear()
    shop.cache.delete("product:pizza")
    with ThreadPoolExecutor(50) as visitors:
        list(visitors.map(get, ["pizza"] * 50))
    return len(questions)


shop.ask_database = count

if __name__ == "__main__":
    print("no lock:  ", crowd(shop.get_product), "questions")
    print("with lock:", crowd(get_with_lock), "question")
