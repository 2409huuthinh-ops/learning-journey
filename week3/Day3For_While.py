for i in range(5):
    print("Lan", i)

fruits = ["tao", "cam", "xoai"]
for fruit in fruits:
    print("Toi thich", fruit)

for index, fruit in enumerate(fruits, start=1):
    print(index, fruit)

count = 3
while count > 0:
    print("Dem nguoc", count)
    count -= 1

for n in range(10):
    if n == 3:
        continue      # bo qua 3
    if n == 6:
        continue
    if n == 8:
        break        # dung o 8
    print(n)

so = int(input("Nhap so"))
for i in range(1,11):
    print(f"{so} x {i} = {so *i}" )