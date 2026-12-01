
numbers = input("Nhap cac so nhi phan: ").split(",")

result = []

for number in numbers:
    number = number.strip()

    decimal = int(number, 2)

    if decimal % 5 == 0:
        result.append(number)

print(",".join(result))
