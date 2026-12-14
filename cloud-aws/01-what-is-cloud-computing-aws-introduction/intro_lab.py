"""Read a named object from a bucket."""

def read_object(bucket, key):
    if key not in bucket:
        raise KeyError(key)
    return bucket[key]


if __name__ == "__main__":
    print(read_object({'reports/monday.txt': 'Draft'}, 'reports/monday.txt'))
