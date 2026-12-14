"""Make a release depend on its checks."""

def can_package(checks):
    required = ('build', 'tests')
    return all(checks.get(name) is True for name in required)


if __name__ == "__main__":
    print(can_package({'build': True, 'tests': True}))
