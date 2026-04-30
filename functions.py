# Dollarizer function

def dollarizer(words1):
    return words1.replace("s", "$")

statement1 = input("Type anything here: ")

dollarizer_output = dollarizer(statement1)
print(dollarizer_output)


# Eurizer function

def eurizer(words2):
    return words2.replace("e", "€")

statement2 = input("Type anything here: ")

eurizer_output = eurizer(statement2)
print(eurizer_output)

# Replacer function (combination of Dollarizer & Eurizer functions)

def replacer(words3):
    substitute = words3.replace("e", "€")
    overall_substitute = substitute.replace("€", "$")
    return overall_substitute

statement3 = input("Type anything here: ")

replacer_output = replacer(statement3)
print(replacer_output)

# Alternate form of above Replacer function (more efficient code)

def replacer(words_3, char1, char2):
    return words_3.replace(char1, char2)

enter_words_3 = input("Type anything here: ")
enter_char1 = input("Type first character here: ")
enter_char2 = input("Type second character here: ")

replacer_display = replacer(enter_words_3, enter_char1, enter_char2)
print(replacer_display)

# wonky_text function (substitute s for $, e for € and i for £)

def wonky_function(words4, char1, char2, char3):
    return words4.replace("s", char1).replace("e", char2).replace("i", char3)

enter_words4 = input("Type anything here: ")
enter_char1 = input("Type first character here: ")
enter_char2 = input("Type second character here: ")
enter_char3 = input("Type third character here: ")

wonky_function_display = wonky_function(enter_words4, enter_char1, enter_char2, enter_char3)
print(wonky_function_display)

# Celcius to Farenheit function

def celcius_to_fahrenheit(degree_celcius):
    return ((degree_celcius * 5)/9) - 32

celcius_temperature = float(input("Enter temperature here in degree celcius: "))

fahrenheit_temperature = celcius_to_fahrenheit(celcius_temperature)
print(f"Your Celcius temperature in Fahrenheit is: {fahrenheit_temperature} degree F")

# Age in years converted in days

def age_in_days(age):
    return age * 365

age_in_years = int(input("Enter YOUR age here in years: "))

converted_in_days = age_in_days(age_in_years)
print(f"Your age when converted in days is: {converted_in_days} days")

# Simple interest function

def simple_interest(principal, interest_rate, time):
    return principal * interest_rate * time

principal_deposited = float(input("Enter initial amount in your bank account: "))
yearly_interest = float(input("Enter percentage interest per year: "))
time_in_years = float(input("Enter total number of years amount had been in the account: "))

total_interest = simple_interest(principal_deposited, yearly_interest, time_in_years)
print(f"In total, you have accumulated ${total_interest} worth of interest in your bank account")

# plan_finances function

def simple_interest(principal, interest_rate, time, target):
    interest = principal * interest_rate * time
    if interest < target:
        print("You haven't reached your financial goal!")
    else:
        print("You have reached your financial goal!")

principal_deposited = float(input("Enter initial deposit in your bank account: "))
yearly_interest = float(input("Enter interest rate per year: "))
time_in_years = float(input("Enter total number of years initial deposit had been in the account: "))
financial_goal = float(input("Enter your accumulated interest target here: "))

simple_interest(principal_deposited, yearly_interest, time_in_years, financial_goal)

# Rectangle area function

def rectangle_area(l, w):
    return l * w

# Circle area function
import math

def circle_area(r):
    return math.pi * (r ** 2)

# Triangle area function

def triangle_area(b, h):
    return (b * h)/2

# Square perimeter function

def square_perimeter(x)
    return x * 4

# circle_details() function
import math

def circle_details(r):
    circle_circumference = 2 * math.pi * r
    circle_area = math.pi * (r ** 2)
    print(f"Circle circumference is: {circle_circumference} cm")
    print(f"Circle area is: {circle_area} cm²")

radius = float(input("Enter radius numerical value here: "))

circle_details(radius)

# geometry() function
import math

def geometry(n):
    square_perimeter = 4 * n
    square_area = n ** 2
    circle_perimeter = 2 * math.pi * n
    circle_area = math.pi * (n ** 2)
    if square_perimeter > circle_perimeter:
        print("Square circumference is larger than that of circle")
    elif circle_perimeter > square_perimeter:
        print("Circle circumference is larger than that of square")
    else:
        print("Square circumference is equal to that of circle")
    if square_area > circle_area:
        print("Square area is larger than that of circle")
    elif circle_area > square_area:
        print("Circle area is larger than that of square")
    else:
        print("Square area is equal to that of circle")

side = float(input("Enter radius or side length here: "))

geometry(side)


def dollarizer(words: str) -> str:

    return words.replace("s", "$")



def enter_string_here(prompt: str) -> str:

    write_here = input(prompt)

    return write_here



def main():

    words = enter_string_here("Type anything here: ")
    dollarized_words = dollarizer(words)
    print(f"Your dollarized string is: {dollarized_words}")

    

if __name__ == "__main__":

    main()