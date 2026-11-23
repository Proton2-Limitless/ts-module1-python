# Ask for a fraction like 3/4 and print the fuel level as a percentage
#1% or less prints E, 99% or more prints F. Handle ValueError and ZeroDivisionError.

def fuel_level():
    while True:
        try:
            fraction = input("Enter the fuel level as a fraction (e.g., 3/4): ")
            numerator, denominator = map(int, fraction.split('/'))
            if denominator == 0:
                raise ZeroDivisionError
            percentage = (numerator / denominator) * 100

            if percentage <= 1:
                print("E")
            elif percentage >= 99:
                print("F")
            else:
                print(f"{percentage:.0f}%")
            break
        except ValueError:
            print("Invalid input. Please enter a fraction in the format 'numerator/denominator'.")
        except ZeroDivisionError:
            print("Denominator cannot be zero. Please enter a valid fraction.")    

fuel_level()