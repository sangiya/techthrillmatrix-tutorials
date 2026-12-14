"""Compare desired and running copies."""

def replica_difference(desired, running):
    return desired - running


if __name__ == "__main__":
    print(replica_difference(3, 2))
