# Multiple choice quiz program.

print("Welcome to your general knowledge quiz.")

print("You need to first select your subject of choice.")

# Select subject of choice

subject_of_choice = '''
Choose your subject of choice:
1. Math
2. Computer Science
3. Geography
'''
subject_choice_list = ['Math', 'Computer Science', 'Geography']

print(subject_of_choice)

selection_0 = int(input("Based on aforementioned list and subject you opt for, select a number 1 to 3: "))

# Math subject selection

if selection_0 == 1:

    # Let know user he or she opted for a Math quiz

    print(f"You have opted for a quick {subject_choice_list[selection_0 - 1]} quiz.")

    # Let us start with 1st Math question

    math_question_1 = '''
    1st Question

    What operation to perform if you want to obtain the length of a side from the volume of a cube:
    1. square root
    2. division
    3. cube root
    4. multiplication
    5. addition
    '''

    math_list_1 = ['square root', 'division', 'cube root', 'multiplication', 'addition']

    print(math_question_1)

    # Let user enter his answer by typing corresponding digit (1 to 5)

    math_answer_1 = int(input("Enter answer by typing corresponding a number from 1 to 5: "))

    # In case user chose right answer

    if math_answer_1 == 3:

        math_exact_answer_1 = math_list_1[math_answer_1 - 1]

        math_result_1 = 'OK'

        math_score_1 = 1

        math_answer_1_declaration = ' IS THE CORRECT ANSWER.'

    # In case user chose wrong answer

    else:

        math_exact_answer_1 = math_list_1[math_answer_1 - 1]

        math_result_1 = 'NO'

        math_score_1 = 0

        math_answer_1_declaration = ' IS THE WRONG ANSWER, CORRECT ONE IS ' + math_list_1[2] + '.'

    # Let us proceed with 2nd Math question

    math_question_2 = '''
    2nd Question

    Number 2 belongs to which set:
    1. rational numbers
    2. natural numbers
    3. complex numbers
    4. real numbers
    5. None above
    '''
    math_list_2 = ['rational numbers', 'natural numbers', 'complex numbers', 'real numbers', 'None above']

    print(math_question_2)

    # Let user enter his answer by typing corresponding digit (1 to 5)

    math_answer_2 = int(input("Enter answer by typing a corresponding number from 1 to 5: "))

    # In case user chose right answer

    if math_answer_2 == 2:

        math_exact_answer_2 = math_list_2[math_answer_2 - 1]

        math_result_2 = 'OK'

        math_score_2 = 1

        math_answer_2_declaration = ' IS THE CORRECT ANSWER.'

    # In case user chose wrong answer

    else:

        math_exact_answer_2 = math_list_2[math_answer_2 - 1]

        math_result_2 = 'NO'

        math_score_2 = 0

        math_answer_2_declaration = ' IS THE WRONG ANSWER, CORRECT ONE IS ' + math_list_2[1] + '.'

    # Let us proceed with 3rd Math question

    math_question_3 = '''
    3rd Question

    Number 1.5 belongs to which set:
    1. real numbers
    2. natural numbers
    3. rational numbers
    4. complex numbers
    5. None above
    '''
    math_list_3 = ['real numbers', 'natural numbers', 'rational numbers', 'complex numbers', 'None above']

    print(math_question_3)

    # Let user enter his answer by typing corresponding digit (1 to 5)

    math_answer_3 = int(input("Enter answer by typing a corresponding number from 1 to 5: "))

    # In case user chose right answer

    if math_answer_3 == 1:

        math_exact_answer_3 = math_list_3[math_answer_2 - 1]

        math_result_3 = 'OK'

        math_score_3 = 1

        math_answer_3_declaration = ' IS THE CORRECT ANSWER.'

    # In case user chose wrong answer

    else:

        math_exact_answer_3 = math_list_3[math_answer_3 - 1]

        math_result_3 = 'NO'

        math_score_3 = 0

        math_answer_3_declaration = ' IS THE WRONG ANSWER, CORRECT ONE IS ' + math_list_3[0] + '.'

    # Let us proceed with 4th Math question

    math_question_4 = '''
    4th Question

    Which of these is considered a prime number:
    1. 20
    2. 9
    3. 81
    4. 100
    5. 17
    '''
    math_list_4 = ['20', '9', '81', '100', '17']

    print(math_question_4)

    # Let user enter his answer by typing corresponding digit (1 to 5)

    math_answer_4 = int(input("Enter answer by typing a corresponding number from 1 to 5: "))

    # In case user chose right answer

    if math_answer_4 == 5:

        math_exact_answer_4 = math_list_4[math_answer_4 - 1]

        math_result_4 = 'OK'

        math_score_4 = 1

        math_answer_4_declaration = ' IS THE CORRECT ANSWER.'

    # In case user chose wrong answer

    else:

        math_exact_answer_4 = math_list_4[math_answer_4 - 1]

        math_result_4 = 'NO'

        math_score_4 = 0

        math_answer_4_declaration = ' IS THE WRONG ANSWER, CORRECT ONE IS ' + math_list_4[4] + '.'

    # Let us finish with 5th Math question

    math_question_5 = '''
    5th Question

    Regarding the cube root of a number, what is the best answer:
    1. it can be negative
    2. it can be positive
    3. it can never be negative
    4. it can never be positive
    5. it can either be positive or negative depending on that initial number
    '''
    math_list_5 = ['it can be negative', 'it can be positive', 'it can never be negative', 'it can never be positive', 'it can either be positive or negative depending on that initial number']

    print(math_question_5)

    # Let user enter his answer by typing corresponding digit (1 to 5)

    math_answer_5 = int(input("Enter answer by typing a corresponding number from 1 to 5: "))

    # In case user chose right answer

    if math_answer_5 == 5:

        math_exact_answer_5 = math_list_5[math_answer_5 - 1]

        math_result_5 = 'OK'

        math_score_5 = 1

        math_answer_5_declaration = ' IS THE CORRECT ANSWER.'

    # In case user chose wrong answer

    else:

        math_exact_answer_5 = math_list_5[math_answer_5 - 1]

        math_result_5 = 'NO'

        math_score_5 = 0

        math_answer_5_declaration = ' IS THE WRONG ANSWER, CORRECT ONE IS ' + math_list_5[4] + '.'

    print("") # Use this input for formatting purposes only (it helps create space between lines on the output)

    print(f"Question 1 {math_result_1}")
    print(math_exact_answer_1 + math_answer_1_declaration)

    print("")

    print(f"Question 2 {math_result_2}")
    print(math_exact_answer_2 + math_answer_2_declaration)

    print("")

    print(f"Question 3 {math_result_3}")
    print(math_exact_answer_3 + math_answer_3_declaration)

    print("")

    print(f"Question 4 {math_result_4}")
    print(math_exact_answer_4 + math_answer_4_declaration)

    print("")

    print(f"Question 5 {math_result_5}")
    print(math_exact_answer_5 + math_answer_5_declaration)

    print("")

    total_score = math_score_1 + math_score_2 + math_score_3 + math_score_4 + math_score_5

    print(f"HENCE, TOTAL SCORE IS {total_score}/5")








# Question j OK
# Answer i was correct

# Question j X
# Answer i was wrong, correct one is Answer i*

# HENCE, TOTAL SCORE IS n/5