# rotate
def rotate(length, first_digits, last_digit):
    a = last_digit * (10 ** (length - 1))
    b = a + first_digits
    return b

num = int(input())
length = len(str(num))
last_digit = num % 10
first_digits = num // 10
result = rotate(length, first_digits, last_digit)
print(result)