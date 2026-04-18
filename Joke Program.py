import time

print("What do you get when you cross a snowman with a vampire?")
joke1 = input()
if joke1.lower() == "frostbite" or joke1.upper() == "FROST BITE":
    print("Correct! Frostbite is the answer.")
else:
    print("Sorry, that's not the right answer.")

print("Why don't scientists trust atoms?")
joke2 = input()   
if joke2.lower() == "because they make up everything" or joke2.upper() == "BECAUSE THEY MAKE UP EVERYTHING":
    print("Correct! Because they make up everything.")
else:
    print("Sorry, that's not the right answer.")

print("What do dentists call an astronaut\'s cavity?")
joke3 = input()
if joke3.lower() == "a black hole" or joke3.upper() == "A BLACK HOLE":
    print("Correct! A black hole is the answer.")
else:
    print("Sorry, that's not the right answer.")

print("Knock knock?")
time.sleep(1)
print("Who\'s there?")
time.sleep(1)
print("Interrupting cow.")
time.sleep(1)
print("Interrupting cow who?")
time.sleep(1)
print("Interrupting cow w MOO!")