# Python native classes and collection types
#
# 1. Definition: A class is a blueprint/type for values. Names such as
#    `__class__` are "dunder" names (double-underscore names); an object's
#    `__class__` attribute identifies its class. Built-in/native classes are
#    provided by Python itself.
# 2. Syntax: create a value with `ClassName(...)`, then inspect it with
#    `value.__class__` (or `type(value)`).
# 3. Examples: each section includes the type syntax and a sample value.

# int: whole numbers. Syntax: int(value)
integer_value = int("42")
print(integer_value, integer_value.__class__)

# float: floating-point numbers. Syntax: float(value)
float_value = float("3.5")
print(float_value, float_value.__class__)

# complex: real and imaginary parts. Syntax: complex(real, imaginary)
complex_value = complex(2, 3)
print(complex_value, complex_value.__class__)

# bool: truth values, True or False. Syntax: bool(value)
bool_value = bool(1)  # bool(0) is False.
print(bool_value, bool_value.__class__)

# NoneType: the type of None. Obtain it with type(None); None is a singleton.
none_value = None
NoneType = type(None)
print(none_value, none_value.__class__)

# str: Unicode text. Syntax: str(value)
text_value = str(123)
print(text_value, text_value.__class__)

# bytes: immutable bytes. Syntax: bytes(iterable) or text.encode(encoding)
bytes_value = "hello".encode("utf-8")
print(bytes_value, bytes_value.__class__)

# list: mutable, ordered collection. Syntax: list(iterable) or [items]
list_value = list(("red", "blue"))
print(list_value, list_value.__class__)

# tuple: immutable, ordered collection. Syntax: tuple(iterable) or (items)
tuple_value = tuple([1, 2, 3])
print(tuple_value, tuple_value.__class__)

# dict: mutable key/value mapping. Syntax: dict(...) or {key: value}
dict_value = dict(name="Ada", language="Python")
print(dict_value, dict_value.__class__)

# set: mutable collection of unique items. Syntax: set(iterable) or {items}
# Use set() to create an empty set; {} creates an empty dictionary.
set_value = set([1, 2, 2, 3])
print(set_value, set_value.__class__)



pname = "user437"
PId = 12345
pcost = 380000
pstatus = "True"
print(pname)
print("product name is ", pname)
print("product ID is ", PId)
print("product cost is ", pcost)
print("product status is ", pstatus)
print("------------------------------------")
print("------------------------------------")

pname = 'Webex'
pid = 832493
pstatus = 'In Training'
puser = "anelakur"
pmanager = 'Rama'

print(f'product name is: {pname}')
print("------------------------------------")
print(f'product ID is: {pid}')
print("------------------------------------")
print(f'product status is: {pstatus}')
print("------------------------------------")
print(f'product user is: {puser}')
print("------------------------------------")
print(f'product manager is: {pmanager}')