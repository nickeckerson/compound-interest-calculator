# Module 2 In-Class Activity Program 3

p = float(input("Initial principle: "))
e = float(input("Interest rate:"))
r = e / 100
n = float(input("How many times does interest apply annually: "))
t = float(input("How many years have passed: "))
a = p * (1 + r / n) ** (n * t)

print(f"You now have ${a:.2f}")

