n = input("Enter a Number: ")
count = 1
max_count = 1
valueis = n[0]

for i in range(1, len(n)):
    if n[i] == n[i - 1]:
        count += 1
    else:
        count = 1

    if count > max_count:
        max_count = count
        valueis = n[i]

print(max_count, valueis)
