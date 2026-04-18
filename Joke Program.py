#allows to use time related functions
import time

#Asking the user for their name
print("Kindly enter your name:")
#stores the user input in a variable called Name
Name = input().strip()
#Assigning a default name if the user does not enter a proper name
if Name.strip() == "":
    Name = "Ayanokoji"
    print("Since you have not entered a proper name your name is going to be Ayanokoji.")
    #welcomes the user to the joke program
print(f"Hello {Name}! Welcome to the Joke Program! Let's get started with some fun jokes!")
#waits for 2 seconds before printing the next line
time.sleep(2)

#Creates a loop that will allow the user to play the joke program multiple times without having to restart the program
while True:
   
    #creates a variable to keep track of the score
    score = 0

    #prints the joke onto the console
    print("What do you get when you cross a snowman with a vampire?")
    #gets the user input and stores it in a variable and removes any extra spaces from the input
    joke1 = input().strip()

    #If the user does not enter a proper answer, it will print the correct answer for the joke
    if joke1 == "":
        print("Since you have not entered a proper answer, let me tell you the answer it is Frostbite.")
    #checks if the user input is correct, ignoring case sensitivity
    if joke1.lower() == "frostbite" or joke1.upper() == "FROST BITE" or joke1.upper() == "A FROSTBITE" or joke1.lower() == "a frostbite":
        print("Correct! Frostbite is the answer. A true bite made of frost! That's a chilling joke!")
        #increases the score by 1 if the answer is correct
        score += 1
        #tells the user the correct answer if they got it wrong, but only if they entered something (not an empty string)
    elif joke1 not in ["frostbite", "FROST BITE", "A FROSTBITE", "a frostbite"] and joke1 != "":
        print("Sorry, that's not the right answer. The correct answer is Frostbite.")

    #repeating the same process for the next joke
    print("Why don't scientists trust atoms?")
    joke2 = input().strip()

    if joke2.strip() == "":
        print("Since you have not entered a proper answer, let me tell you the answer it is Because they make up everything.")
    if joke2.lower() == "because they make up everything" or joke2.upper() == "BECAUSE THEY MAKE UP EVERYTHING" or joke2.lower() == "Because they make up every thing" or joke2.upper() == "BECAUSE THEY MAKE UP EVERY THING":
        print("Correct! Because they make up everything. Including jokes!")
        score += 1
    elif joke2 not in ["because they make up everything", "BECAUSE THEY MAKE UP EVERYTHING", "Because they make up every thing", "BECAUSE THEY MAKE UP EVERY THING"] and joke2 != "":
        print("Sorry, that's not the right answer. The correct answer is Because they make up everything.")

    #repeating the same process for the next joke
    print("What do dentists call an astronaut\'s cavity?")
    joke3 = input().strip()

    if joke3.strip() == "":
        print("Since you have not entered a proper answer, let me tell you the answer it is A black hole.")
    if joke3.lower() == "a black hole" or joke3.upper() == "A BLACK HOLE" or joke3.lower() == "a black hole" or joke3.upper() == "A BLACK HOLE" or joke3.lower() == "black hole" or joke3.upper() == "BLACK HOLE":
        print("Correct! A black hole is the answer a very big black hole.")
        score += 1
    elif joke3 not in ["a black hole", "A BLACK HOLE", "A black hole", "a BLACK HOLE", "black hole", "BLACK HOLE"] and joke3 != "":
        print("Sorry, that's not the right answer. The correct answer is A black hole.")

    #repeats the same process for the next joke
    print("What is a physicist\'s favorite food?")
    joke4 = input().strip()
    if joke4.strip() == "":
        print("Since you have not entered a proper answer, let me tell you the answer it is Fission chips.")
    if joke4.lower() == "fission chips" or joke4.upper() == "FISSION CHIPS" or joke4.lower() == "a fission chip" or joke4.upper() == "A FISSION CHIP":
        print("Correct! Fission chips is the answer a very tasty chip!")
        score += 1
    elif joke4 not in ["fission chips", "FISSION CHIPS", "a fission chip", "A FISSION CHIP"] and joke4 != "":
        print("Sorry, that's not the right answer. The correct answer is Fission chips.")
    time.sleep(1)
    #calculates the final score 
    print("Calculating your final score...")
    time.sleep(1)
    #prints the final score to the user
    print(f"{Name}, your final score is {score}/4.")
    #calculates the percentage score and prints it to the user
    print("your percentage score is " + str((score/4)*100) + "%")

    #using the score to give a bonus joke if the user got all the jokes right
    if score == 4:
        print(f"Great job, {Name}! You got all the jokes right!\n As a result, you have unlocked a bonus joke!")
        #waits for 1 second before printing the next line
        time.sleep(2)
        print("Here it comes...")
        time.sleep(2)
        #prints knock knock joke
        print("Knock knock?")
        #waits for 1 second before printing the next line
        time.sleep(2)
        #prints the next line of the joke after one second
        print("Who\'s there?")
        #waits for 1 second before printing the next line
        time.sleep(2)
        #the process is repeated for the next line of the jokes
        print("Interrupting cow.")
        time.sleep(2)
        print("Interrupting cow who?")
        time.sleep(2)
        print("Interrupting cow w MOO!")
        time.sleep(2)

    #using the score to determine the final message to the user
    elif score == 3:
        print(f"Good job, {Name}! You got 3 out of 4 jokes right. That's a great score! Keep up the good work and you'll be a joke master in no time!")
    elif score == 2:
        print(f"Not bad, {Name}! You got 2 out of 4 jokes right. Keep practicing and you'll get them all next time!")
    elif score == 1:
        print(f"Better luck next time, {Name}! You got 1 out of 4 jokes right. Don't worry, keep trying and you'll improve!")
    else:
        print(f"Don't give up, {Name}! You didn't get any jokes right this time, but with a little practice, you'll be a joke master in no time!")

    #prints a goodbye message to the user
    print(f"Thanks for playing the joke program, {Name}! Hope you had fun and learned some new jokes to share with your friends!")

    # Asking the user if they want to retry the joke program
    print("\nDo you want to retry the joke program? type (y/n)\n WARNING: If you do not type 'y' or 'n', the program will assume you want to exit for security reasons and will close the program.")
    # Using '>>' looks like a professional terminal prompt and makes the user feel like they are interacting with a real program, enhancing the user experience.
    choice = input(">> ").strip().lower() 

    if choice == 'y':
        # If the user chooses 'y', we will restart the loop and play again
        print("Restarting the joke program...")
        time.sleep(0.5)
        continue 
    
    # If the user chooses 'n', we will print a goodbye message and exit the loop
    elif choice == 'n':
        print(f"It's been good having fun with you {Name}.")
        break 
    
    else:
        # If the user enters anything other than 'y' or 'n', we will assume they want to exit for security reasons
        print("Since you did not give a correct response this program is getting closed.")
        time.sleep(1)
        exit()