balance = 0
plu = {
    4011: 0.55,
    94011: 0.75,
    3283: 1.99,
    3107: 1.19,
    4067: 1.69,
    94067: 2.29,
    4062: 0.79,
    94062: 1.29,
    4087: 0.99,
    4046: 1.00,
    }

while True:
    try:
        itemprice = float(input("Enter an item price, a code in the 'plu' dictionary or type \"0\" (zero) to get the balance due: "))
        if int(itemprice) in plu:
            balance += plu[int(itemprice)]
        else:
            balance += float(itemprice)
        break
    except ValueError:
        print("That isn't a valid price or a look-up code, try again.")
        

while itemprice != 0:
    try:
        itemprice = float(input("Enter another item price or type \"0\" to get the balance due: "))
        if int(itemprice) in plu:
            balance += plu[int(itemprice)]
        else:
            balance += float(itemprice)
    except ValueError:
        print("That isn't a valid price or a look-up code, try again.")
    
if itemprice == 0:
    print("Your total is", str(round(balance, 2)) + ".", "How much will you pay?")
    cash_input = float(input())

if cash_input >= round(balance, 2):
    change = cash_input - balance
    print("\nYour change is", str(round(change, 2)) + ", thank you for shopping at Corada!")
else:
    while True:
        balance -= cash_input
        print("The remaining amount due is", str(round(balance, 2)) + ", enter another amount of cash:")
        cash_input = float(input())
        if cash_input >= round(balance, 2):
            change = cash_input - balance
            print("We are here 1")
            break
        else:
            balance -= cash_input
            print("we are here 2")
            continue



# change = cash_input - balance
balance -= cash_input

