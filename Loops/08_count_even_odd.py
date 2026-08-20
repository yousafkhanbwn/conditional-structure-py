even_count = 0
odd_count = 0

n = int(input("Enter a number: "))

for num in range(1, n + 1):
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Even = ", even_count)
print("odd = ", odd_count)
