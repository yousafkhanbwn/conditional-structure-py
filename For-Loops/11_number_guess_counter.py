secret = 7
attempt = 0

guess = int(input("Enter guess: " ))

while guess != secret:
    attempt += 1
    guess = int(input("Enter guess: "))
attempt += 1

print("Correct!")
print("Attempt = ", attempt)