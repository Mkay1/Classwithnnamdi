from textblob import TextBlob
Name = input("Enter your name👦🏾👧🏾: ").capitalize()
Surname = input("Enter Your Surname👦🏾👧🏾: ").capitalize()
print (f"good morning {Name} {Surname}👋🏾, nice to meet you")
Feeling = input("How are you: ")
p = TextBlob(Feeling).sentiment.polarity
if p > 0:
    print("GREAT! you are having a good day😃")
    Coding = input("What are you doing today🧐: ").capitalize()
    
    print("Wow. Good luck😉")
    Lunch = input("What is for lunch today🧐🍽️: ")
    print("yum yum. enjoy your lunch🍩")
elif p < 0:
    print("Oops! sorry about that, I hope you get cheered up 🍻🥂")
    Coding = input("What are you doing today🧐: ")
    print("Wow. Good luck😉")
    Lunch = input("What is for lunch today🧐🍽️: ")
    print("yum yum. enjoy your lunch🍩")