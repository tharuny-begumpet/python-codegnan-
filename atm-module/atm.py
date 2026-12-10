import bank

balance_after_withdraw = bank.withdraw(5000)
print(balance_after_withdraw)
balance_after_deposit = bank.deposit(2000)
print(balance_after_deposit)
balance_check = bank.check_balance()
print(balance_check)
change_pin = bank.change_pin(8907654231,1345)
print("pin changed")
