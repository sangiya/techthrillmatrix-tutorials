def share_first_try(price, friends):
    part = price // friends
    return [part] * friends


def share(price, friends):
    part, rest = divmod(price, friends)
    return [part + 1] * rest + [part] * (friends - rest)
