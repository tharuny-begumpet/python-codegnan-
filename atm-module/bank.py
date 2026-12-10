def check_balance():
    return balance

balance = 20000
def deposit(amount):
    global balance
    if amount < 0:
        return "deposit can't be possible"
    global balance
    balance = balance + amount
    return balance

balance = 20000

def withdraw(amount):
    global balance

    if amount < balance:
        balance = balance - amount
        return balance
    else:
        raise ValueError("Insufficient funds")

def change_pin(card_no, pin):
    if card_no == 123456789012 and pin == 1234:
        pin=int(input("enter new pin"": "))
    else:
        return "invalid card number or pin"
