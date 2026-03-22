import time
import random

###############################################################################


def print_pause(string):
    # the print_pause function prints a string and pause for 2 seconds
    # and by pause i mean it sleeps for 2 seconds
    print(string)
    time.sleep(2)

###############################################################################


def input_checker(size):
    # the input_checker function takes the input of the user and
    # checks if the input is valid
    choice = input("your choice: ")
    while choice not in ["1", "2", "3"]:
        choice = input("please enter a valid number: ")
    choice = int(choice)
    if size == 2:
        while choice not in [1, 2]:
            choice = int(input("please enter a valid number: "))
    elif size == 3:
        while choice not in [1, 2, 3]:
            choice = int(input("please enter a valid number: "))
    return choice

###############################################################################


def the_beginning():
    # start the game and tells you the beginning of the story
    print_pause("you are a normal boy in third prep")
    print_pause("your school starts at 7:45 and you have to be there at 7:30")
    print_pause("you woke up at 5:00 AM")
    print_pause("you feel very tired")
    print_pause("what will you do now")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("Enter 1 to go back to bed")
    print_pause("Enter 2 to make a cup of coffee and start studying")
    choice = input_checker(2)
    if choice == 1:
        go_to_bed()
    elif choice == 2:
        study_in_morning()

###############################################################################


def go_to_bed():
    # print what will happen if you went to bed
    print_pause("you decided to go to bed and didn't study")
    print_pause("you stay asleep until your mother wake you up at 8:00 AM")
    print_pause("you mother is now angry because you are late for school")
    print_pause("you go to school quickly")
    print_pause("and your mother doesn't give you any money as a punishment")
    print_pause("when you get to school")
    print_pause("the guards doesn't let you in since you are late")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do now")
    print_pause("Enter 1 to climb the school wall")
    print_pause("Enter 2 to go back home")
    print_pause("Enter 3 to wander around the city")
    choice = input_checker(3)
    if choice == 1:
        climb_the_school_wall()
    elif choice == 2:
        home("no")
    elif choice == 3:
        dont_know_where_to_go("no", "no")

###############################################################################


def climb_the_school_wall():
    # print what will happen if you climbed the school wall
    print_pause("you decided to climb the school wall")
    print_pause("you got into the school and you go to your class")
    print_pause("the teacher isn't happy because you are late")
    print_pause("after sometime in the class")
    print_pause("the teacher say he will ask a surprise question")
    print_pause("if anyone answer right he will get 5 pounds")
    print_pause("you have 50% chance to answer right")
    print_pause("cause he may ask about the last lesson which "
                "you didn't study")
    print_pause("or the lesson before it which you studied ")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do")
    print_pause("enter 1 to raise your hand")
    print_pause("enter 2 to don't answer")
    choice = input_checker(2)
    if choice == 1:
        raise_your_hand_didnt_study()
    elif choice == 2:
        dont_answer()

###############################################################################


def dont_answer():
    # prints what will happen if you didn't answer the question
    print_pause("you decide to not answer the question")
    print_pause("you don't raise your hand")
    print_pause("your friend answers instead so he gets the 5 pounds")
    rest_of_the_school_day("yes", "no")

###############################################################################


def raise_your_hand_didnt_study():
    # prints what will happen
    # if you tried to answer a question without studying in the morning

    global pounds_score
    random_event = random.randint(1, 2)
    print_pause("you decided to raise your hand")
    if random_event == 1:
        print_pause("the question was about")
        print_pause("the lesson before the last lesson which you studied")
        print_pause("which makes you able to answer it")
        print_pause("the teacher happily gives you 5 pounds")
        pounds_score += 5
    elif random_event == 2:
        print_pause("the question was about")
        print_pause("the last lesson which you didn't study")
        print_pause("which makes you unable to answer it")
        print_pause("the teacher isn't happy that you didn't study")
        print_pause("your friend answers the question and takes the 5 pounds")
    print_pause(f"you have {pounds_score} pounds")
    rest_of_the_school_day("yes", "no")

###############################################################################


def rest_of_the_school_day(school, study):
    # prints what will happen in the school day
    # if you didn't study in the morning
    print_pause("you continue the school day normally")
    print_pause("and leave the school at 2:00 pm")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do now")
    print_pause("enter 1 to go home")
    print_pause("enter 2 to go to an internet cafe with your friend")
    print_pause("enter 3 to wander around the city")
    choice = input_checker(3)
    if choice == 1:
        home(study)
    elif choice == 2:
        cafe_after_school(study)
    elif choice == 3:
        dont_know_where_to_go(school, study)

###############################################################################


def dont_know_where_to_go(school, study):
    # prints what will happen if you decided to wander around the city
    print_pause("you decided to wander around the city")
    print_pause("you don't know what to do or where to go")
    print_pause("but you are just walking")
    if school == "yes":
        library_park(school, study)
    elif school == "no":
        random_event = random.randint(1, 2)
        if random_event == 1:
            print_pause("while walking you found 5 pounds on the ground")
            global pounds_score
            pounds_score += 5
            print_pause(f"you have {pounds_score} pounds")
            print_pause("what will you do now")
            print_pause("enter 1 to go buy indomie")
            print_pause("enter 2 to go to an internet cafe")
            print_pause("enter 3 to continue walking as normal")
            choice = input_checker(3)
            if choice == 1:
                buying_indomie(school, study)
            elif choice == 2:
                internet_cafe_alone(school, study)
            elif choice == 3:
                print_pause("you decided to continue walking as normal")
                library_park(school, study)
        elif random_event == 2:
            library_park(school, study)

###############################################################################


def internet_cafe_alone(school, study):
    # print what will happen at the internet cafe alone
    print_pause("you decided to go to an internet cafe")
    print_pause("when you got there you found it empty")
    print_pause("because everyone is at school")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do now")
    print_pause("enter 1 to play alone")
    print_pause("enter 2 to leave the internet cafe and start walking")
    print_pause("enter 3 to go buy some indomie")
    choice = input_checker(3)
    if choice == 1:
        play_alone(study)
    elif choice == 2:
        print_pause("you decided to leave the internet cafe "
                    "and start walking")
        library_park(school, study)
    elif choice == 3:
        print_pause("you left the internet cafe and")
        buying_indomie(school, study)

###############################################################################


def play_alone(study):
    # prints what will happen when you decide to play alone
    print_pause("you decided to play alone")
    print_pause("you aren't happy that you are alone")
    print_pause("and you regret spending 5 pounds to play alone")
    global pounds_score
    pounds_score += -5
    print_pause(f"you have {pounds_score} pounds")
    print_pause("you continue playing until the school day ends")
    print_pause("and then")
    home(study)

###############################################################################


def buying_indomie(school, study):
    # prints what will happen if you bought indomie
    print_pause("you decided to go buy indomie to eat")
    print_pause("you went to a near shop and bought cooked indomie")
    print_pause("you have spent 5 pounds")
    global pounds_score
    pounds_score += -5
    print_pause(f"you have {pounds_score} pounds")
    print_pause("the shop was busy because")
    print_pause("many people were buying indomie as a quick meal")
    print_pause("before going to their work")
    print_pause("that's why the the worker asked you")
    print_pause("to go buy a box of indomie from a nearby supermarket")
    print_pause("what will you do now")
    print_pause("enter 1 to help the man")
    print_pause("enter 2 to say that you will be late for school")
    choice = input_checker(2)
    if choice == 1:
        help_the_indomie_worker(school, study)
    elif choice == 2:
        dont_help_the_indomie_worker(school, study)

###############################################################################


def dont_help_the_indomie_worker(school, study):
    # prints what will happen if you don't help the indomie worker
    print_pause("you decided to lie to the man")
    print_pause("you told him that you will be late for school")
    print_pause("and must go very quickly")
    print_pause("the man doesn't reply")
    print_pause("you go and continue walking")
    library_park(school, study)

###############################################################################


def help_the_indomie_worker(school, study):
    # print what will happen when you help the indomie worker
    print_pause("you decided to help the man")
    print_pause("he gives you some money")
    print_pause("you go to the nearest supermarket and buy a box of indomie")
    print_pause("you bring it to the man")
    print_pause("the man was happy for your help")
    print_pause("and gives you 10 pounds")
    global pounds_score
    pounds_score += 10
    print_pause(f"you have {pounds_score} pounds")
    print_pause("after that you go and continue walking")
    library_park(school, study)

###############################################################################


def library_park(school, study):
    # prints what will happen while walking
    print_pause("as you walk you find the city library open")
    print_pause("and the city park open")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do now")
    print_pause("enter 1 to go to the library")
    print_pause("enter 2 to go to the park")
    print_pause("enter 3 to continue walking")
    choice = input_checker(3)
    if choice == 1:
        library(school, study)
    elif choice == 2:
        park(school, study)
    elif choice == 3:
        continue_walking(school, study)

###############################################################################


def continue_walking(school, study):
    # prints what will happen if you continue walking
    print_pause("you decided to continue walking with no purpose")
    if school == "yes":
        print_pause("you continue walking until sunset and then")
    elif school == "no":
        print_pause("you continue walking until the school day ends")
        print_pause("and then")
    home(study)

###############################################################################


def park(school, study):
    # prints what will happen if you went to the city park
    print_pause("you decided to go rest at the city park")
    print_pause("after a while")
    print_pause("a man asked you to walk his dog for 30 mins for 10 pounds")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do")
    print_pause("enter 1 to agree on his offer and walk his dog")
    print_pause("enter 2 to say 'sorry i can't i'm tired'")
    choice = input_checker(2)
    if choice == 1:
        walk_the_dog(school, study)
    elif choice == 2:
        dont_walk_the_dog(school, study)

###############################################################################


def dont_walk_the_dog(school, study):
    # prints what will happen if you didn't walk the man's dog
    print_pause("you decided to not walk the dog")
    print_pause("you say you are tired and can't walk the dog")
    print_pause("the man leaves")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("after that")
    if school == "yes":
        print_pause("you stay until sunset and then")
    elif school == "no":
        print_pause("you stay at the park until the school day ends")
        print_pause("and then")
    home(study)

###############################################################################


def walk_the_dog(school, study):
    # prints what will happen if you walked the man's dog
    print_pause("you agree to walk the man's dog")
    print_pause("the dog was so cute and you enjoyed walking it")
    print_pause("after 30 mins you bring the dog to his owner")
    print_pause("and he gives you 10 pounds")
    global pounds_score
    pounds_score += 10
    print_pause(f"you have {pounds_score} pounds")
    print_pause("after that")
    if school == "yes":
        print_pause("you stay until sunset and then")
    elif school == "no":
        print_pause("you stay at the park until the school day ends")
        print_pause("and then")
    home(study)

###############################################################################


def library(school, study):
    # prints what will happen in the library
    print_pause("you decided to go to the library")
    print_pause("in the library you find your favorite book")
    print_pause("and you start reading it")
    print_pause("after a while")
    print_pause("the library worker asks you to help him arrange the books")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do")
    print_pause("enter 1 to tell the man that you can't help him")
    print_pause("enter 2 to help the man")
    choice = input_checker(2)
    if choice == 1:
        dont_help_the_library_guy(school, study)
    elif choice == 2:
        help_the_guy_at_the_library(school, study)

###############################################################################


def help_the_guy_at_the_library(school, study):
    # prints what will happen if you help the man at the library
    print_pause("you decided to help the man arrange the books")
    print_pause("after you finish the man gives you 10 pounds for your help")
    global pounds_score
    pounds_score += 10
    print_pause(f"you have {pounds_score} pounds")
    print_pause("after that")
    if school == "yes":
        print_pause("you realize it's now sunset")
    elif school == "no":
        print_pause("you realize that the school day has ended")
    print_pause("and you have to go home")
    print_pause("but you feel sad because")
    print_pause("you didn't have the chance to read your favorite book")
    print_pause("he worker notice that and he let you borrow the book")
    print_pause("you felt so happy and took the book and then")
    home(study)

###############################################################################


def dont_help_the_library_guy(school, study):
    # prints what will happen if you didn't help the guy
    print_pause("you decided to not help the guy")
    print_pause("you tell the guy that you are doing a research")
    print_pause("and can't help him")
    print_pause("the guy leaves you to continue reading")
    if school == "yes":
        print_pause("you stay until sunset and then")
    elif school == "no":
        print_pause("you stay until the school day ends and then")
    home(study)

###############################################################################


def cafe_after_school(study):
    # prints will happen if you went to an internet cafe
    # and didn't study in the morning
    if study == "yes":
        internet_cafe_with_study(study)
    elif study == "no":
        global pounds_score
        if pounds_score >= 5:
            internet_cafe_with_no_study()
        else:
            print_pause("you decided to go to an internet cafe "
                        "with your friend")
            dont_have_money()

###############################################################################


def internet_cafe_with_study(study):
    # print what will happen if you went to an internet cafe and studied in the
    # morning
    print_pause("you decided to go to an internet cafe with your friend")
    print_pause("you enjoy playing with him")
    state = random.choice(["won", "lost"])
    print_pause(f"you {state} but that doesn't make any of you sad")
    print_pause("you have spent 5 pounds")
    global pounds_score
    pounds_score += -5
    print_pause(f"you have {pounds_score} pounds")
    print_pause("you two play until sunset and then")
    home(study)

###############################################################################


def dont_have_money():
    # prints what you can do if you don't have money for internet cafe
    print_pause("but you have less than 5 pounds")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do now")
    print_pause("enter 1 to to go home")
    print_pause("enter 2 to borrow 5 pounds from your friend")
    choice = input_checker(2)
    random_event = random.randint(1, 2)
    if choice == 1:
        if random_event == 1:
            home("no")
        else:
            finds_a_shopkeeper_while_going_home()
    elif choice == 2:
        borrow_money_from_friend()

###############################################################################


def borrow_money_from_friend():
    # prints what will happen if you borrowed money from friend
    print_pause("you decided to borrow some money from your friend")
    print_pause("he gives you 5 pounds")
    global pounds_score
    pounds_score += 5
    print_pause(f"you have {pounds_score} pounds")
    print_pause("but you will owe him 5 pounds")
    print_pause("after that")
    internet_cafe_with_no_study("yes")

###############################################################################


def finds_a_shopkeeper_while_going_home():
    # prints what will happen if you finds a shopkeeper that needs help
    # while going home
    print_pause("you decided to go home")
    print_pause("while going home")
    print_pause("a shopkeeper asks you to help him arrange the products boxs")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do")
    print_pause("enter 1 to help him")
    print_pause("enter 2 to say sorry and go home")
    choice = input_checker(2)
    if choice == 1:
        help_the_shopkeeper_arrange_the_boxs()
    elif choice == 2:
        home("no")

###############################################################################


def help_the_shopkeeper_arrange_the_boxs():
    # prints what will happen if you helped the shopkeeper
    print_pause("you decided to help the man arrange the boxs")
    print_pause("after you help the man")
    print_pause("he gives you 10 pounds for your help")
    global pounds_score
    pounds_score += 10
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do now")
    print_pause("enter 1 to go home")
    print_pause("enter 2 to go back to the internet cafe")
    choice = input_checker(2)
    if choice == 1:
        home("no")
    elif choice == 2:
        internet_cafe_with_no_study()

###############################################################################


def internet_cafe_with_no_study(borrow):
    # prints what will happen if you go to an internet cafe after school
    # without studying
    print_pause("you decided to go to an internet cafe with your friend")
    print_pause("you had a great time playing with him there")
    state = random.choice(["won", "lost"])
    print_pause(f"you {state} but that doesn't make anyone of you two sad")
    print_pause("you have spent 5 pounds")
    global pounds_score
    pounds_score += -5
    print_pause(f"you have {pounds_score} pounds")
    if borrow == "yes":
        print_pause("but since you owe him 5 pounds")
        pounds_score += -5
        print_pause(f"you have {pounds_score} pounds")
    print_pause("you go back home and get there late")
    print_pause("and because of that you didn't study")
    print_pause("you got grounded and wasn't able to leave the home")
    print_pause("and you mother doesn't give you any money as punishment")
    print_pause("you go to bed in sadness as this is your bedtime")
    print_pause("and the day ends")

###############################################################################


def home(study):
    # prints what will happen when you go home
    print_pause("you decided to go home")
    print_pause("when you gets home you enter your room")
    print_pause(f"you have {pounds_score} pounds")
    print_pause("what will you do now")
    print_pause("enter 1 to start studying")
    print_pause("enter 2 to play on your pc")
    choice = input_checker(2)
    if choice == 1:
        study_after_school()
    elif choice == 2:
        if study == "no":
            play_on_pc_with_no_study()
        elif study == "yes":
            playing_pc_after_studying()

###############################################################################


def play_on_pc_with_no_study():
    # prints what will happen if you played on pc without studying
    print_pause("you decided to play some games on your pc")
    print_pause("you play for a long time and your mother notice that ")
    print_pause("she discovered that you didn't study")
    print_pause("you got grounded and wasn't able to get out of home ")
    print_pause("she doesn't give you any money too")
    print_pause("you go to sleep in sadness as there is nothing you can do")
    print_pause("cause it's your bedtime")

###############################################################################


def study_after_school():
    # prints what will happen if you studied after school
    print_pause("you decided to study")
    print_pause("while you are studying your mother comes to your room")
    print_pause("she sees you studying which makes her happy")
    print_pause("she gives you 10 pounds as a gift")
    global pounds_score
    pounds_score += 10
    print_pause(f"you have {pounds_score} pounds")
    print_pause("you finish studying")
    print_pause("what will you do now")
    print_pause("enter 1 to go buy candy")
    print_pause("enter 2 to call a friend and go to an internet cafe")
    print_pause("enter 3 to play on your pc")
    choice = input_checker(3)
    if choice == 1:
        buy_candy()
    elif choice == 2:
        cafe_after_studying()
    elif choice == 3:
        playing_pc_after_studying()

###############################################################################


def cafe_after_studying():
    # prints what will happen when you go to an internet cafe after studying
    print_pause("you decided to call your friend and go to an internet cafe")
    print_pause("your friend agreed")
    print_pause("you played some games together")
    state = random.choice(["won", "lost"])
    print_pause(f"you {state} against him")
    print_pause("but that doesn't make any of you sad ")
    print_pause("you both have a great time and were happy")
    print_pause("you have spent 5 pounds")
    global pounds_score
    pounds_score += -5
    print_pause(f"you have {pounds_score} pounds")
    print_pause("after that you went back home")
    print_pause("when you got home")
    playing_pc_after_studying()

###############################################################################


def buy_candy():
    # prints what will happen when you buy candy after studying after school
    print_pause("you decided to go buy some candy")
    print_pause("you went to a near store and bought some candy")
    print_pause("it costs 5 pounds")
    global pounds_score
    pounds_score += -5
    print_pause(f"you have {pounds_score} pounds")
    random_event = random.randint(1, 2)
    if random_event == 1:
        print_pause("while eating the candy")
        print_pause("you found 10 pounds inside")
        pounds_score += 10
        print_pause(f"you have {pounds_score} pounds")
    print_pause("after eating the candy")
    print_pause("the shopkeeper asks you to help him close the store")
    print_pause("what will you do")
    print_pause("enter 1 to help him")
    print_pause("enter 2 to say sorry and go home")
    choice = input_checker(2)
    if choice == 1:
        help_the_man_close_the_store()
        pass
    elif choice == 2:
        print_pause("you decided to not help the man")
        print_pause("you tell the man that you are on a hurry")
        print_pause("and have to go home")
        print_pause("you go home")
        print_pause("when you got home")
        playing_pc_after_studying()

###############################################################################


def help_the_man_close_the_store():
    # prints what will happen if you helped the man
    print_pause("you decided to help the man close the store")
    print_pause("he gives you 10 pounds for your help")
    global pounds_score
    pounds_score += 10
    print_pause(f"you have {pounds_score} pounds")
    print_pause("after helping the man you go back home")
    print_pause("when you got home")
    playing_pc_after_studying()

###############################################################################


def playing_pc_after_studying():
    # print what will happen if you played on pc after studying
    print_pause("you decided to play some computer games")
    print_pause("you sat on your desk and played games")
    print_pause("until it became your bedtime")
    print_pause("you go to sleep and the day ends")

###############################################################################


def study_in_morning():
    # print what will happen if you study
    print_pause("you decided to study")
    print_pause("you study until it's 7:30 AM")
    print_pause("your mother wakes up and sees you studying")
    print_pause("and it makes her happy")
    print_pause("she gave you 10 pounds as a gift")
    global pounds_score
    pounds_score += 10
    print_pause(f"you now have {pounds_score} pounds")
    print_pause("you go to school and get there on time")
    print_pause("at the school the teacher asks a question")
    print_pause("what will you do")
    print_pause("enter 1 to raise your hand")
    print_pause("enter 2 to don't answer")
    choice = input_checker(2)
    if choice == 1:
        answer_the_question_if_studied("yes", "yes")
    elif choice == 2:
        dont_answer_the_question_if_studied("yes", "yes")

###############################################################################


def dont_answer_the_question_if_studied(school, study):
    # print what will happen if you don't answer the question
    # and have studied in the morning
    print_pause("you decided not to answer")
    print_pause("your friend answers the question")
    print_pause("the teacher gives him 10 pounds as a gift")
    print_pause("you regret not answering")
    print_pause("after that")
    rest_of_the_school_day(school, study)

###############################################################################


def answer_the_question_if_studied(school, study):
    # print what will happen
    # if you answered the teacher question and have studied
    # in the morning
    print_pause("you decided to raise your hand")
    print_pause("the teacher lets you answer")
    print_pause("and since you have studied in the morning")
    print_pause("you was able to answer correctly")
    print_pause("the teacher happily gives you 10 pounds")
    global pounds_score
    pounds_score += 10
    print_pause(f"you have {pounds_score} pounds")
    print_pause("after that")
    rest_of_the_school_day(school, study)


###############################################################################

# start the game by calling the the_beginning function
# and ask to play agian when you finish the game
while True:
    # pounds is the score cause the story is in real life
    # and there is no score in real life
    pounds_score = 0
    the_beginning()
    if pounds_score >= 15:
        print_pause("Congratulations you won the game")
        print_pause("you gathered more than 15 pounds "
                    "by the end of the day")
        print_pause(f"you have gathered {pounds_score} pounds "
                    "by the end of the day")
    else:
        print_pause("sorry you lost the game")
        print_pause("you wasn't able to gather 15 pounds "
                    "by the end of the day")
        print_pause(f"you have gathered {pounds_score} pounds "
                    "by the end of the day")
    play_agian = input("do you want to play agian (y/n): ")
    while play_agian not in ["n", "y"]:
        play_agian = input("pleas enter a valid answer (y/n): ")
    if play_agian == "n":
        print_pause("closing the game")
        break
    elif play_agian == "y":
        print_pause("restarting the game")
