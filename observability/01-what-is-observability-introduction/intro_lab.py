"""Follow a request using its ID."""

def trace_messages(entries, request_id):
    return [message for key, message in entries if key == request_id]


if __name__ == "__main__":
    print(trace_messages([('r1', 'start'), ('r2', 'start'), ('r1', 'finish')], 'r1'))
