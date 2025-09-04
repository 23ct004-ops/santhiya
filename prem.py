def main():
    name = input("What's your name? ")
    age = int(input("How old are you? "))
    
    year_to_turn_100 = 2025 + (100 - age)  # assuming current year 2025
    print(f"Hello, {name}! You will turn 100 years old in the year {year_to_turn_100}.")

if __name__ == "__main__":
    main()
