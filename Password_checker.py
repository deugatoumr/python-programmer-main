# Create a password checker program

password_checker_message = """
Enter a password containing at least 7 characters made up of:
at least one lowercase letter,
at least one uppercase letter,
at least one digit from 0 to 9 and,
at least one special character from list !@#$%^&*()-_=+,.;\\[]\?\":'{}|<> 
"""



# Let user know about requirement for a valid password 
print(password_checker_message)




# FUNCTION FOR SCREENING USER'S PASSWORD
def check_password(password):


    # Check number of characters
    if len(password) < 7:
        print("Your password does not meet the minimum number of characters requirement.")
        return False
    

    # Check for lowercase letter
    has_lowercase_letter = any(char.lower() for char in password)

    if not has_lowercase_letter:
        print("Your password has no lowercase letter unlike instructions given above. Please retry.")
        return False


    # Check for uppercase letter
    has_uppercase_letter = any(char.upper() for char in password)

    if not has_uppercase_letter:
        print("Your password has no uppercase letter unlike instructions given above. Please retry.")
        return False


    # Check for special case character
    special_characters = "!@#$%^&*()-_=+,.;[]\?\":'{}|<>"

    has_special_characters = any(char in special_characters for char in password)
    if not has_special_characters:
        print("Your password has no special characters unlike instructions given above. Please retry.")
        return False


    # Check for digit
    has_digits = any(char.isdigit() for char in password)

    if not has_digits:
        print("Your password has no special digit unlike instructions given above. Please retry.")
        return False


    # Conditions for an extremely strong and secure password
    has_more_characters = len(password) >= 12
    has_more_special_characters = sum(char in special_characters for char in password)
    has_more_digits = sum(char.isdigit() for char in password)


    # Let user know how strong his password is based on aforementioned conditions
    if has_more_characters and has_more_special_characters >= 2 and has_more_digits >= 2:
        print("Your password is very strong indeed.")

    else:
        print("Your password is strong.")
    

    return True



password_list = []
max_passwords = 3



# CREATE FUNCTION TO HELP TEST MULTIPLE PASSWORDS SIMULTANEOUSLY
def enter_password():


    # For loop to iterate process of password entry
    for x in range(1, max_passwords + 1):

        user_password = input(f"Enter password {x} of {max_passwords} here: ")

        password_list.append(user_password)


        # Request to have another password added if the user wishes    
        if x < max_passwords:

            print("If you would like to test another password simultaneously,")

            another_password = input("Type letter 'y' for YES but for NO either type (preferably) letter 'n' or any other letter of your choice here: ")


            # In case, user isn't willing to test another password simultaneously
            if another_password != 'y':

                print("No additional password was requested.")
                break



max_attempts = 3



# CREATE PASSWORD CHECK FUNCTION
def check_all_passwords():

    # Start with a loop that will cycle through each password on the list
    for user_password in password_list:

        attempt = 1

        # Every password has a given maximum number of attempts
        while attempt <= max_attempts:

            print(f"This is attempt {attempt} out of {max_attempts} for password number {password_list.index(user_password) + 1}")


            # In case, password passes the validity check,
            if check_password(user_password):

                print(f"Congratulations, password number {password_list.index(user_password) + 1} has passed the password strength test!")
                break


            # In case, it fails validity check, couple more chances are given,
            else:

                if attempt < max_attempts:  

                    print(f"Unfortunately, attempt {attempt} out of {max_attempts} for password number {password_list.index(user_password) + 1} has failed! Try again!")

                    user_password = input("Do some editing such that it can pass password strength test this time, then enter it here: ")    

            attempt += 1


        # Maximum number of attempts has been reached already.
        if attempt > max_attempts:

            print(f"Unfortunately, you have reached limit in number of allowable attempts for password number {password_list.index(user_password) + 1}.")


# Proceed to execute entire program
if __name__ == '__main__':

    enter_password()
    check_all_passwords()




