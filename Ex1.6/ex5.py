
x = int(input("Nhap X: "))
y = int(input("Nhap Y: "))

array = []

for i in range(x):
    row = []

    for j in range(y):
        row.append(i * j)

    array.append(row)

print(array)
