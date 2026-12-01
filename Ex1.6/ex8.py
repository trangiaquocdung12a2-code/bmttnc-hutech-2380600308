
def is_prime(number):
    if number < 2:
        return False

    for i in range(2, number):
        if number % i == 0:
            return False

    return True


n = int(input("Nhap mot so: "))

if is_prime(n):
    print(n, "la so nguyen to")
else:
    print(n, "khong phai so nguyen to")
