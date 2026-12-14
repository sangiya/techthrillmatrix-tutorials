"""Check the text read from a receipt."""

def receipt_lines(recognized_text):
    return [' '.join(line.split())
            for line in recognized_text.splitlines() if line.strip()]


if __name__ == "__main__":
    print(receipt_lines('Notebook   2.50\n\nPen  1.00'))
