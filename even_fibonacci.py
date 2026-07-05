# Even Fibonacci Numbers
# Even Fibonacci Numbers

num1 = 1
num2 = 2
sum_even = 0
# Even Fibonacci Numbers

num1 = 1
num2 = 2
sum_even = 0

while num1 <= 4000000:
    next_num = num1 + num2
    num1 = num2
    num2 = next_num
    # Even Fibonacci Numbers

num1 = 1
num2 = 2
sum_even = 0

while num1 <= 4000000:

    if num1 % 2 == 0:
        sum_even = sum_even + num1

    next_num = num1 + num2
    num1 = num2
    num2 = next_num