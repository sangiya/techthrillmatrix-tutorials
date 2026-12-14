"""Follow lines through a pipe."""

def count_ready(lines):
    selected = [line for line in lines if line.startswith('ready:')]
    return len(selected)


if __name__ == "__main__":
    print(count_ready(['ready: notes', 'draft: lab', 'ready: quiz']))
