name = "  asha perera "

_ = name.strip()  # the new string is not saved
print(repr(name))

name = name.strip()
print(repr(name))
print(name.title())
print(name.upper())
print(name.replace("asha", "ben"))
