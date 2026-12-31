def clean_name(text):
    words = text.split()
    return " ".join(words).title()


def clean_names(names):
    result = []
    for text in names:
        name = clean_name(text)
        if name and name not in result:
            result.append(name)
    return result


def show(names):
    for name in names:
        size = len(name)
        print(f"{name:<14}|{size:>3}")


if __name__ == "__main__":
    raw = [
        "  asha perera",
        "BEN  SILVA ",
        "Asha Perera",
        "  ",
    ]
    show(clean_names(raw))
