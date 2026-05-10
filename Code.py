# 17. Mini bank
balance = 100

amount = int(input("Withdraw: "))

if amount <= balance:
    balance -= amount
    print("New balance:", balance)
else:
    print("Not enough balance")
