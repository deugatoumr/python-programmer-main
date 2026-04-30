# Navigate the Self-Driving Car through Complex City



def move_forward():
    print("moving forward")

def turn(direction):
    print(f"turning {direction}")

def start_engine():
    print("starting engine")

def stop_engine():
    print("stopping engine")

def follow_roundabout(exit_number):
    print(f"taking exit number {exit_number} from the roundabout")


destination = input("Enter your final destination here: ").strip().lower()


def start_journey():

    print("Turn on engine")
    print("What is your final destination?")
    print(f"Final destination is: {destination}")


def library():

    move_forward()
    turn(direction = "left")
    print("you've finally arrived at library destination")
    stop_engine()    
    
def tech_park():

    move_forward()
    turn(direction = "right")
    print("you've finally arrived at tech park destination")
    stop_engine()
   

def hospital():

    print("Take the 1st exit")
    print("you've finally arrived at hospital destination")

def mall():

    print("Take the 2nd exit")
    move_forward()
    turn(direction = "right")
    print(f"you've finally arrived at {destination} destination")

def airport():

    print("Take the 3rd exit")
    print("you've finally arrived at airport destination")

def university():

    print("Take the 4th exit")
    move_forward()
    turn(direction = "left")
    print("you've finally arrived at university destination")

def stadium():

    print("Take the 4th exit")
    move_forward()
    turn(direction = "right")
    print("you've finally arrived at stadium destination")
    


def roundabout(destination):

    move_forward()
    print("Enter roundabout, then drive to your exit based on final destination.")

    if destination == "hospital":
        hospital()
        stop_engine()
        return
    if destination == "mall":
        mall()
        stop_engine()
        return
    if destination == "airport":
        airport()
        stop_engine()
        return
    if destination == "university":
        university()
        stop_engine()
        return
    if destination == "stadium":
        stadium()
        stop_engine()
        return
    


def techville_city_center(destination):
    
    print("Departure from Techville City Center.")
    start_journey()

    if destination == "library":
        library()
        return
    if destination == "tech park":
        tech_park()
        return
    if destination == "hospital" or destination == "mall" or destination == "airport" or destination == "university" or destination == "stadium":
        roundabout(destination)
        return
    


techville_city_center(destination)