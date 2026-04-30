
def check_for_digits(digit_checked_word: str) -> bool:

    """
    This function takes uuser string input and checks if all characters are digits and validate with a boolesn value.
    Args:
        digit_checked_word(str): This is the userr string input which will be checked if all characters are digits or not.
    Returns:
        bool: This is the function output which is a 'True' or 'False' Boolean value depending on the user input.
    """

    return digit_checked_word.isdigit()



def word_count(words_to_be_counted: str) -> int:

    """
    This function takes userr string input and count every single word and yield it in the form of interger.
    Args:
    words_to_be_counted(str): This is the user input string whosee words will be counted.
    Returns:
    int: This is the function output and it is just an integer from userr word count.
    """

    return len(words_to_be_counted.split(" "))


def replace_a_to_o(letters: str) -> str:

    """
    This function takes user input string input and convert any 'a' letter into 'o' letter.
    Args:
       letters(str): The string that the user wants to replace 'a' letter with 'o' letter.
    Returns:
       str: The string with 'a' letters replaced with 'o' letters.
    """

    return letters.replace("a", "o")


def lowercase_letter(word_to_be_lowercased: str) -> str:

    """""
    This function takws a string input and converts all characters to lowercase.
    Args:
    word_to_be_lowercased(str): The string that the the user did input ready to be cnverted to lowerrcase
    Returns:
    str: This is the function output which is the input string with all characters in lowercase.
    """

    return word_to_be_lowercased.lower()


def uppercase_letters(word_to_be_uppercased: str) -> str:

    """"
    This function takes a string input and returns the string with all characters converted to uppercase.
    Args:
        word_to_be_uppercased (str): The input string that the user wants to convert to uppercase.
    Returns:
        str: The input string with all characters in uppercase.
    """

    return word_to_be_uppercased.upper()



def dollarizer(word_to_be_dollarized: str) -> str:

    """"
    This funtion turns letter 's' in the word entered into a '$ symbol.
    Args:
    word_to_be_dollarized(str): The word that the user wants to dollarize.
    Returns:
    str: Sring with ''s' replace with '$' symbol.
    """

    return word_to_be_dollarized.replace("s", "$").replace('s', '$')


def eurizer(word_to_be_eurized: str) -> str:

    """
    This funtion converts letter 'e' from user string input to '€' symbol.
    Args:
    word_to_be_eurized(str): The string that the user wants to eurize.
    Returns:
    str: String whose letter 'e got replaced to '€' symbol.
    """

    return word_to_be_eurized.replace('E', '€').replace('e', '€')



def dollarizer_and_eurizer(word_to_be_dollarized_and_eurized: str) -> str:

    """
    This function converts letter 's' to '$' symbol and letter 'e' to '€' symbol in the user string input.
    Args:
    word_to_be_dollarized_and_eurized(str): The string that the user wants to dollarize and eurize.
    Returns:
    str: String with 's' replaced with '$' symbol and 'e' replaced with '€' symbol.
    """

    return dollarizer(eurizer(word_to_be_dollarized_and_eurized))



def name_to_initials(person_name: str) -> str:

    """
    This function takes someone's name as string input and converts it into its corresponding initials.
    Args:
        name(str): The name that the user wants to convert to initials.
    Returns:
        str: The initials of the provided name.
    """

    return "".join([word[0].upper() for word in person_name.split()])


def string_length(my_string: str) -> int:

    """
    This function takes a string a and outputs a number (integer) corresponding to its length.
    Args:
        my_string(str): Input is string whose length will be calculated.
    Returns:
        int: This is the number which repreesents the length of the input string.
    """

    return len(my_string)


def get_user_input(prompt: str) -> str:

    """
    This function prompts the user for input and returns the entered string.
    Args:
        prompt(str): The message displayed to the user when asking for input.
    Returns:
        str: Output string after function transformation.
    """
    return input(prompt)


def main():

    word_to_be_uppercased = get_user_input("Type word to be uppercased here: ")
    word_to_be_dollarized = get_user_input("Type words to be dollarized here: ")
    word_to_be_eurized = get_user_input("Type words to be eurized here: ")
    word_to_be_dollarized_and_eurized = get_user_input("Type words to be dollarized and eurized here: ")
    word_to_be_lowercased = get_user_input("Type words to be lowercased here: ")
    letters = get_user_input("Type words whose letter 'a' will be replaced to 'o' here: ")
    words_to_be_counted = get_user_input("Type words to be counted here: ")
    digit_checked_word  = get_user_input("Type word to be checked for digits here: ")
    person_name = get_user_input("Type person's name to be initialed here: ")
    my_string = get_user_input("Type string to be measured here: ")

    print(f"Dollarized word is: {dollarizer(word_to_be_dollarized)}")
    print(f"Uppercase letter statement is: {uppercase_letters(word_to_be_uppercased)}")
    print(f"Eurized word is: {eurizer(word_to_be_eurized)}")
    print(f"Dollarized and eurized word is: {dollarizer_and_eurizer(word_to_be_dollarized_and_eurized)}")
    print(f"Lowercase letter quote is: {lowercase_letter(word_to_be_lowercased)}")
    print(f"Initials of the person's name are: {name_to_initials(person_name)}")
    print(f"Statement whose letter 'a' is replacedwith 'o' is: {replace_a_to_o(letters)}")
    print(f"Word count is: {word_count(words_to_be_counted)}")
    print(f"Are all characters digits? Answer is: {check_for_digits(digit_checked_word)}")
    print(f"Length of the string is: {string_length(my_string)}")

if __name__ == "__main__":

    main()



