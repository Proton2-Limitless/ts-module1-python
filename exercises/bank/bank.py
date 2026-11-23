def bank():
    greetings = input("Welcome to the bank! How can i help you today?").strip().lower()
    charges = 0
    print(f"Hello, {greetings}!")

    if greetings.startswith("hello"):
        charges = 0
    elif greetings.startswith("h") and not greetings.startswith("hello"):
        charges = 20
    else:
        charges = 100

    print(f"Your charges are: ${charges}")
    return charges

bank()