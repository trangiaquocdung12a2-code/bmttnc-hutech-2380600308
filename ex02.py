
import re

text = input("Nhap chuoi: ")

numbers = re.findall(r'-?\d+', text)

positive_sum = 0
negative_sum = 0

for number in numbers:
    value = int(number)

    if value < 0:
        negative_sum += value

    positive_sum += abs(value)

print("Gia tri duong:", positive_sum)
print("Gia tri am:", negative_sum)
