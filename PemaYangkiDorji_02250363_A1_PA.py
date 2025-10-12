# 1. Perfect Number Checker
def perfect_number_sum():
    """
    Checks if a number entered by the user is a perfect number.
    
    A perfect number is a number that is equal to the sum of its proper divisors.
    The user is prompted to input an integer, and the program prints whether it
    is a perfect number or not.
    """
    """
    Checks if a number entered by the user is a perfect number.
    """
    try:
        n = int(input("Enter a number to check if it is a perfect number: "))
    except ValueError:
        print("Invalid input! Please enter an integer.")
        return

    total = 0
    for i in range(1, n):
        if n % i == 0:
            total += i

    if total == n:
        print(f"{n} is a Perfect Number.")
    else:
        print(f"{n} is not a Perfect Number.")

# 2. Weight Unit Converter
def weight_converter():
    """
    Converts weight between kilograms and pounds based on user choice.
    
    User selects 'K' to convert kilograms to pounds, or 'P' to convert pounds
    to kilograms. The function handles invalid input and prints the result.
    """
    conv_type = input("Enter conversion type ('K' for kg to pounds, 'P' for pounds to kg): ").upper()
    if conv_type == "K":
        try:
            kg = float(input("Enter weight in kilograms: "))
        except ValueError:
            print("Invalid input! Please enter a numeric value.")
            return
        lbs = round(kg * 2.20462, 2)
        print(f"{kg} kilograms = {lbs} pounds")
        
    elif conv_type == "P":
        try:
            lbs = float(input("Enter weight in pounds: "))
        except ValueError:
            print("Invalid input! Please enter a numeric value.")
            return
        kg = round(lbs / 2.20462, 2)
        print(f"{lbs} pounds = {kg} kilograms")
        
    else:
        print("Invalid option! Please enter 'K' or 'P'.")

# 3. Vowel Counter
def vowel_counter():
    """
    Counts how many vowels (a, e, i, o, u) are in a word or sentence.
    Asks the user to type something and shows the total number of vowels.
    """
    text = input("Enter any word or sentence: ")
    vowels = "aeiouAEIOU"
    count = 0

    for x in text:
        if x in vowels:
            count += 1

    print(f"Number of vowels: {count}")

# 4. Average and Range Finder
def average_and_range():
    """
    Finds the average and range of numbers.
    Asks the user how many numbers to enter, takes each number, 
    and shows the average and the difference between the biggest and smallest number.
    """

    try:
        total_number = int(input("How many numbers do you want to enter? "))
    except ValueError:
        print("Invalid input! Please enter an integer.")
        return

    numbers = []
    for i in range(total_number):
        try:
            num = float(input(f"Enter number {i+1}: "))
            numbers.append(num)
        except ValueError:
            print("Invalid input! Please enter a numeric value.")
            return

    average = sum(numbers) / len(numbers)
    value_range = max(numbers) - min(numbers)

    print(f"Average: {average}, Range: {value_range}")

# 5. String Reverser with Word Count
def string_reverser():
    """
    Reverses a string and counts the number of words.
    
    The user inputs a sentence, and the function prints the reversed string
    and the total number of words in the original sentence.
    """
    text = input("Type a sentence: ")
    reversed_text = text[::-1]
    words = text.split()
    word_count = len(words)
    print("Reversed string:", reversed_text)
    print("Word count:", word_count)

# 6. Specific Word Counter in Text File
import urllib.request

def specific_word_counter():
    """
    Counts occurrences of specific words in a text fetched from a URL.
    
    The function fetches text from a predefined URL and counts how many times
    the words 'is', 'are', 'has', and 'have' appear in the text.
    """
    url = "https://gist.github.com/konrados/a1289ade329ac6f4598ebf5ee3dbcb3c"
    words_to_check = ["is", "are", "has", "have"]

    try:
        response = urllib.request.urlopen(url)
        text = response.read().decode('utf-8').lower()
    except Exception as e:
        print("Error fetching the text from URL:", e)
        return

    for word in words_to_check:
        count = text.split().count(word)
        print(f'"{word}": {count}')

#Options
def main():
    """
    Shows a menu with six options for the user to choose from.
    Lets the user pick a function (1-6) or exit (0).
    After running a function, asks if the user wants to try another.
    """
    while True:
        print("Select a function(1-6):" )
        print("1. Check if a number is perfect")
        print("2. Convert weight units")
        print("3. Count vowels in string")
        print("4. Find average and range of numbers")
        print("5. Reverse string and count words")
        print("6. Count specific words in text file")
        print("0. Exit program")

        choice = input("Enter your choice: ")

        if choice == "1":
            perfect_number_sum()
        elif choice == "2":
            weight_converter()
        elif choice == "3":
            vowel_counter()
        elif choice == "4":
            average_and_range()
        elif choice == "5":
            string_reverser()
        elif choice == "6":
            specific_word_counter()
        elif choice == "0":
            print("Thanks for playing! See you next time.")
            break
        else:
            print("Invalid choice! Please enter a number from 0 to 6.")

        again = input("Would you like to try another function? (yes/no): ").lower()
        if again != 'yes':
            print("Goodbye!")
            break

main()
