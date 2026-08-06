import random


# -----------------------------
# TEMPERATURE CONVERTER
# -----------------------------
def temperature_converter():
    print("\n--- Temperature Converter ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Choose a conversion: ")

    try:
        temperature = float(input("Enter temperature: "))

        if choice == "1":
            fahrenheit = (temperature * 9 / 5) + 32
            print(f"{temperature}°C = {fahrenheit:.2f}°F")

        elif choice == "2":
            celsius = (temperature - 32) * 5 / 9
            print(f"{temperature}°F = {celsius:.2f}°C")

        else:
            print("Invalid conversion choice.")

    except ValueError:
        print("Please enter a valid number.")


# -----------------------------
# DISTANCE CONVERTER
# -----------------------------
def distance_converter():
    print("\n--- Distance Converter ---")
    print("1. Kilometers to Miles")
    print("2. Miles to Kilometers")

    choice = input("Choose a conversion: ")

    try:
        distance = float(input("Enter distance: "))

        if choice == "1":
            miles = distance * 0.621371
            print(f"{distance} km = {miles:.2f} miles")

        elif choice == "2":
            kilometers = distance * 1.60934
            print(f"{distance} miles = {kilometers:.2f} km")

        else:
            print("Invalid conversion choice.")

    except ValueError:
        print("Please enter a valid number.")


# -----------------------------
# CURRENCY RATE STUB
# -----------------------------
def currency_converter():
    print("\n--- Currency Rate Stub ---")
    print("This is a demonstration rate only.")
    print("1. USD to XAF")

    choice = input("Choose an option: ")

    if choice == "1":
        try:
            usd = float(input("Enter amount in USD: "))

            # Example/demo rate, not a live exchange rate
            rate = 600
            xaf = usd * rate

            print(f"{usd:.2f} USD = {xaf:.2f} XAF")
            print("(Demo rate: 1 USD = 600 XAF)")

        except ValueError:
            print("Please enter a valid number.")

    else:
        print("Invalid currency choice.")


# -----------------------------
# CONVERTER MENU
# -----------------------------
def converter():
    while True:
        print("\n===== CONVERTER =====")
        print("1. Temperature")
        print("2. Distance")
        print("3. Currency Rate")
        print("4. Back to Main Menu")

        choice = input("Choose an option: ")

        if choice == "1":
            temperature_converter()

        elif choice == "2":
            distance_converter()

        elif choice == "3":
            currency_converter()

        elif choice == "4":
            break

        else:
            print("Invalid choice. Please select 1-4.")


# -----------------------------
# NUMBER GUESSING GAME
# -----------------------------
def guess_game(max_attempts=5):
    secret_number = random.randint(1, 100)
    attempts = 0

    print("\n===== NUMBER GUESSING GAME =====")
    print("I have chosen a number between 1 and 100.")
    print(f"You have {max_attempts} attempts.")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        attempts += 1

        if guess == secret_number:
            print(f"🎉 Correct! You guessed it in {attempts} attempt(s).")
            break

        elif guess < secret_number:
            print("Hint: Too low!")

        else:
            print("Hint: Too high!")

        remaining = max_attempts - attempts

        if remaining > 0:
            print(f"Attempts remaining: {remaining}")

    else:
        print("\nSorry! You used all your attempts.")
        print(f"The correct number was {secret_number}.")


# -----------------------------
# MAIN MENU
# -----------------------------
def main():
    while True:
        print("\n======================")
        print("       UNITBOX")
        print("======================")
        print("1. Convert")
        print("2. Guess Game")
        print("3. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            converter()

        elif choice == "2":
            guess_game()

        elif choice == "3":
            print("Thank you for using UnitBox. Goodbye!")
            break

        else:
            print("Invalid choice. Please choose 1, 2, or 3.")


# Start the program
if __name__ == "__main__":
    main()