# Program flow

def start_engine():
    print("Turn on Your engine")

def shut_engine():
    print("Turn off Your engine")

def moving_forward():
    print("Go straight")

def turn(direction):
    print(f"Turn {direction}")

def final_destination(destination):
    print(f"You have arrived at Your {destination} destination")

destination = input("Enter Your destination here: ")

if destination == "school" or destination == "mall":
    start_engine()
    moving_forward()
    turn("left")
    if destination == "school":
        moving_forward()
        turn("left")
        final_destination("school")
        shut_engine()
    else:
        moving_forward()
        turn("right")
        final_destination("mall")
        shut_engine()
elif destination == "grocery store" or destination == "dentist":
    start_engine()
    moving_forward()
    turn("right")
    moving_forward()
    if destination == "grocery store":
        turn("right")
        final_destination("grocery store")
        shut_engine()
    else:
        turn("left")
        final_destination("dentist")
        shut_engine()
elif destination == "restaurant":
    start_engine()
    moving_forward()
    final_destination("restaurant")
    shut_engine()
else:
    print("Invalid destination")
