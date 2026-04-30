# loop app

potions = {
    'Invisible Potion': ['Moonstone', 'Dragon scale', 'Fairy dust'],
    'Flying Potion': ['Phoenix feather', 'Troll tooth', 'Mermaid scale'],
    'Healing Potion': ['Unicorn horn', 'Elf hair', 'Golden apple']
}

potion_types = []

for potion in potions.keys():
    potion_types.append(potion)

print("These are all the potion types:")    
print(potion_types)

potion_indexes = []
potion_numbers = []

for potion_type in potion_types:
    potion_index = potion_types.index(potion_type)
    potion_indexes.append(potion_index)
    potion_number = potion_index + 1
    potion_numbers.append(potion_number)
    print(f"For {potion_type}, corresponding potion number is: {potion_number}")

potion_number = int(input("That being said, enter number for your chosen potion here: "))

potion_index = potion_number - 1

while potion_index < 3:
    print(f"So you are trying to make the {potion_types[potion_index]}!")
    print("Proceed to purchase necessary ingredients.")
    ingredient = 0
    while ingredient < 3:
        potions[potion_types[potion_index]][ingredient]
        if ingredient == 2:
            print("Purchase made!")
            print(f"Congratulations! You just bought {potions[potion_types[potion_index]][ingredient]} ingredient!")
            print(f"Finally, you have all necessary ingredients; you can proceed to make {potion_types[potion_index]}.")
            break
        elif ingredient < 2:
            print("Purchase made!")
            print(f"Congratulations! You just bought {potions[potion_types[potion_index]][ingredient]} ingredient!")
            print(f"You still need to buy another ingredient to make {potion_types[potion_index]}.")
            print("If you need nothing else and/or already have remaining ingredient, TYPE n OTHERWISE TYPE y BELOW:")
            answer1 = input("TYPE n OR y HERE: ")
            if answer1 == 'n':
                print(f"Entire purchase process will be halted since you do not need any other ingredient for {potion_types[potion_index]}")
                break               
            elif answer1 == 'y':
                print("Proceed to purchase next ingredient.")
        ingredient += 1
    break


# Error handling

try:
    numerator = int(input("Enter numerator numerical value here: "))
    denominator = int(input("Enter denominator numerical value here: "))
    result = numerator / denominator
except ZeroDivisionError:
    print("Division is undefined since denominator is equal to zero.")
except ValueError:
    print("Enter a numerical integer value for the input.")
else:
    print("No error found!")
finally:
    print("This message has to be displayed irrespective!")