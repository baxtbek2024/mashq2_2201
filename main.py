#1-masala
a = int(input("1-son: "))
b = int(input("2-son: "))
c = int(input("3-son: "))

max_son = a

if b > max_son:
    max_son = b
if c > max_son:
    max_son = c

print("Eng katta son:", max_son)

#2-masala
n = int(input("Nechta son kiritasiz: "))
yigindi = 0

for i in range(n):
    son = int(input(f"{i+1}-son: "))
    yigindi += son

print("O'rtacha qiymat:", yigindi / n)

#3-masala
n = int(input("Son kiriting: "))
f = 1

for i in range(1, n + 1):
    f *= i

print("Faktorial:", f)

#4-masala
n = int(input("Nechta son: "))
juft_soni = 0

for i in range(n):
    son = int(input(f"{i+1}-son: "))
    if son % 2 == 0:
        juft_soni += 1

print("Juft sonlar soni:", juft_soni)

#5-masala
n = int(input("Nechta son: "))
son = int(input("1-son: "))

min_son = son
max_son = son

for i in range(1, n):
    son = int(input(f"{i+1}-son: "))

    if son < min_son:
        min_son = son
    if son > max_son:
        max_son = son

print("Eng kichik:", min_son)
print("Eng katta:", max_son)
