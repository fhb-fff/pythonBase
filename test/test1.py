a = (1, 1.1, bool(1), "1")
print(a)
bb = [
    bool(13),
    6,
    666,
    6,
]
bb.pop()
bb.pop()
bb.pop()
print(bb)

c = [10.7, 22]
bb += c
print(bb)

bb.sort()
print(bb)
bb.reverse()
print(bb)
bb.clear()
print(bb)


b = ["g", "a", "f", "d", "t"]
b.sort()
print(b)

aa = "精诚所至, 金石为开"
aa = list(aa)
print(aa[2])
print(aa[2:7])
print(aa[::3])
