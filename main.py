# 1 - misol
numbers = (1, 2, 3, 4, 5, 6)
result = list(map(lambda x: x ** 2, numbers))
print(result)


# 2 - misol
royxat = ('salom', 'kitob', 'python')
katta_h = list(map(lambda x: x.upper(), royxat))
print(katta_h)


# 3 - misol
numbers = (5, 4, 8, 7, 3)
result = list(map(lambda x: x * 2, numbers))
print(result)


# 4 - misol
royxat = ('salom', 'kompyuter', 'kitob', 'python')
katta_h = list(map(lambda x: len(x), royxat))
print(katta_h)


# 5 - misol
roy1 = (1, 2, 3, 4, 5)
roy2 = (6, 7, 8, 9, 10)
royxat = list(map(lambda a, b: a + b, roy1, roy2))
print(royxat)
