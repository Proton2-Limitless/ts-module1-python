def coke_cost(): 
    accepted_coins = [25,10,5]
    drink_cost = 50
    payment = int(input("Enter the amount of money you are paying for drink (in cents): "))

    while payment not in accepted_coins:
        payment = int(input("Invalid coin. Please enter a valid coin (5, 10, or 25 cents): "))

    while payment < drink_cost:
        balance = drink_cost - payment
        print(f"You still owe: {balance} cents.")
        coin = int(input("Enter additional amount (in cents): "))

        while coin not in accepted_coins:
                coin = int(input("Invalid coin. Please enter a valid coin (5, 10, or 25 cents): "))
        payment += coin
        
    change = payment - drink_cost
    print(f"Your change is: {change} cents.")

coke_cost()

# ACCEPTED_COINS = (25, 10, 5)
# DRINK_COST = 50


# def get_valid_coin(prompt: str) -> int:
#     while True:
#         coin = int(input(prompt))
#         if coin in ACCEPTED_COINS:
#             return coin
#         print("Invalid coin. Please enter a valid coin (5, 10, or 25 cents).")


# def coke_cost() -> None:
#     paid = 0

#     while paid < DRINK_COST:
#         due = DRINK_COST - paid
#         prompt = (
#             "Enter a coin for the drink (5, 10, or 25 cents): "
#             if paid == 0
#             else f"You still owe {due} cents. Enter another coin: "
#         )
#         paid += get_valid_coin(prompt)

#     change = paid - DRINK_COST
#     print(f"Your change is: {change} cents.")


# if __name__ == "__main__":
#     coke_cost()