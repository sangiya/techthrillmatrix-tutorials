def make_greeting(name):
    clean_name = name.strip()
    if clean_name == "":
        return "Please type your name."
    return f"Hello, {clean_name}! Welcome to Python."


if __name__ == "__main__":
    name = input("Your name: ")
    print(make_greeting(name))
