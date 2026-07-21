
# -----TUPLES------

# * cannot be changed

i = (5)
t = (5,) # must add , to make it tuple if we have single val.

print(type(i))
print(type(t))

# Un_PACKING!
a, *b = (1,2,3,4)
print(a)
print(b)

# To update tuple we have to convert tuple to list and update and then convert it back to tuple.


pairs = [(1,2), (3,4)]
for a,b in pairs:
    print(a,b)
    
    
# ---- SETS ----
s = {1,3,4,4} #make suplicates into one.
print(s)

s.add(5)
s.update([7,8])
# s.remove(7)
s.remove(7)

s.discard(7)
print(s)


# ---- DICT ----
dicta = {"a":5,"b":6}
dicta["c"] = 5
print(dicta["a"])
print(dicta.get("c"))

for val in dicta.values():
    print(val)
    
for key in dicta.keys():
    print(key)
    
for k,v in dicta.items():
    print(k,v)