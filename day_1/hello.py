import copy
# print("Hellow world23322!")

# print("What is your name ?")
# input = input()


#  print(f""" My Name is {input}""")

x : int = 4

if not isinstance(x, int):
    print("Error")
else:
    print(x)
    
bool1 = True 
bool2 = 1
bool3 = False # [] - array/list  {} - set  () - tupple
bool4 = 0 # [] {} ()

# // :happy emoji

# list/array
random_list = ["1"]
random_list.append(1)
random_list.append(1)

print(*random_list)
print(len(random_list))

# dict
d1 = {1:2,3:4}
print(d1)


# global keyword!
a = 61
def update():
    global a
    a = 5
    b = 6

c = 7 
d = 8

update()
print(a)
print(d)

    
# type check
print(type(3.14))

# {} - dict ,, {1} - set

# loops

val = "awais"
for x in val:
    print(x,end="")
    
for x in range(len(val)):
    print(val[x])
    
print(val.split())

print(val.replace("a","c"))


# shallow , deepcopy, copy

a1 = [1,2]
b1 = a1

a1.append([1,2])

c1 = a1.copy()

a1.append(4)

d1 = copy.deepcopy(a1)

a1.append(5)


print(a1)
print(b1)
print(c1)
print(d1)


