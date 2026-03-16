
#1-misol
a = [2, 4, 6, 8]
print(len(a))

#2-misol
a = [10, 20, 30]
for i in a:
    print(i)

#3-misol
a = [5, 7, 9]
print(a)
if 7 in a:
    print("Bor")
else:
    print("Yo'q")

#4-misol
a = [1, 3, 5, 7]
for i in a:
    print(i)

#5-misol
a = [100, 200, 300]

for i in a:
    print(i * 2)

#1-misol
t = (10, 20, 30)
print(t[1])

#2-misol
t = (5, 6, 7, 8)
print(t[3])

#3-misol
t = (1, 2, 3, 4, 5)
print(len(t))

#4-misol
t = ("olma", "anor", "uzum")
print(t[2])

#5-misol
t = (10, 20, 30, 40)
print(t[:2])

#1-misol
t = (3, 6, 9)
print(t)

#2-misol
t = (100, 200, 300)
print(f"Uzunligi {len(t)}")

#3-misol
t = ("A", "B", "C")
print(t[-1])

#4-misol
t = (7, 14, 21)
for i in t:
        print(i)

#5-misol
t = (1, 2, 3, 4)
print(t[1:3])

#1-misol
a = [1, 2, 3, 4]
a[1] = 50
print(a)

#2-misol
t = (10, 20, 30)
print(t[1])

#3-misol
a = [1,2,3]
t = (4,5,6)
print(a)
print(t)

#4-misol
a = [7,8,9]
t = (10,11,12)
print(t)


#5-misol
a = [3,6,9]
print(a)
a.append(12)
print(a)

#1-misol
d = {"ism":"Ali", "yosh":20}
print(d["ism"])

#2-misol
d = {"a":1, "b":2, "c":3}
print(d.keys())

#3-misol
d = {"x":10, "y":20}
print(d.values())

#4-misol
d = {"name":"Tom", "age":25}
print(d["age"])

#5-misol
d = {"a":5, "b":10}
print(d)

#1-misol
d = dict(a=1, b=2, c=3)
print(d)

#2-misol
d = {"name":"Ali"}
d["age"] = 15
print(d)

#3-misol
d = {"a":10, "b":20}
d["c"] = 30
print(d)

#4-misol
d = {}
d["name"] = "Aziz"
print(d)

#5-misol
d = {"x":1}
d["y"] = 2
print(d)

#1-misol
d = {"a":1,"b":2,"c":3}
print(d.keys())

#2-misol
d = {"x":10,"y":20}
print(d.values())

#3-misol
d = {"a":1,"b":2}
print(d.items())

#4-misol
d = {"name":"Ali","age":20}
for i in d:
    print(i)

#5-misol
d = {"a":5,"b":6,"c":7}
for k,v in d.items():
    print(k,v)

#1-misol
def salom():
    print("Salom")
salom()

#2-misol
def test():
    print("Python")
test()
test()

#3-misol
def xabar():
    print("Hello")
xabar()

#4-misol
def info():
    print("Malumot")
info()

#5-misol
def chiqar():
    print("Test")
chiqar()

#1-misol
def summa(a,b):
    return a+b
print(summa(23, 23))

#2-misol
def kvadrat(x):
    return x*x
print(kvadrat(2))


#3-misol
def salom(ism):
    return ism

res = salom("Sevinch")
print(res)

#4-misol
def kopaytir(a,b):
    return a*b
print(kopaytir(2,3))

#5-misol
def minus(a,b):
    return a-b
print(minus(10,5))
