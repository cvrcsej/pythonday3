n = int(input('Enter an number: '))

sum = 0

temp = n
while temp > 0:
    digits = temp % 10
    sum += digits ** len(str(n))
    temp //= 10

if n == sum:
    print('yes')
else:
    print('no')