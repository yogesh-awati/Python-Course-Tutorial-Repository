'''this is a dictionary example
and dictionaries are mutable data types in python'''
mark = {"a": 90, "b": 80, "c": 70, "d": 60, "e": 50}
print(mark)
print(mark["a"])
print(mark.items())
print(mark.keys())
print(mark.values())
print(mark.get("a"))
print(mark.update({"a": 100}))
print(mark)
print(mark.pop("a"))
print(mark)
print(mark.pop("b", "not found"))
print(mark)

s={}
print(type(s))