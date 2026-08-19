print("MY COUNTDOWN TIMER CHALLENGE")
def countdown(n):
    if n <= 0:
        print("0")
        print("Blast off!")
        return
    print(n)
    countdown(n - 1)

def countup(n):
    if n <= 0:
        return
    countup(n - 1)
    print(n)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)
print("\n--- Countdown from 5 ---")
countdown(5)
print("\n--- Countup to 5 ---")
countup(5)
print("\n--- Factorials ---")
for i in range(1, 6):
    print(f"{i}! = {factorial(i)}")
print("\n--- Base Case Demo ---")
print("factorial(0) =", factorial(0))
print("factorial(1) =", factorial(1))