import time
import random


# colors = ["green" , "blue" , "white" ,"black"]
#
# for i , clo in enumerate(colors ,1):
#     print(f"{i} {clo}")
#
# choices = int(input("what")) -1
# if 0 <= choices < len(colors):
#     choice_color = colors[choices]
#     print(choice_color)


# number = "123-4567-2585"
# last_Number = number[-4:]
# print(f"XXXX-XXXX-{last_Number.upper()}")
#
# number = 3.23434
# age = 425.232
#
# print(f"nubers is {number : 2}")
# print(f"nubers is {age : ^10}")

# print("*********** Calculator **************")
# principle = 0
# time = 0
# rate = 0
#
#
# while True:
#     principle = int(input("Enter the principle amount: "))
#     if principle < 0:
#         print(f"Principle con not be less then 0 ")
#     else:
#         break
#
#
# while True:
#     time = int(input("Enter Time for interest:"))
#     if time < 0:
#         print(f"Time con not be  less then 0 ")
#     else:
#         break
#
# while True:
#     rate = int(input("Enter Rate for interest "))
#     if rate < 0:
#         print(f"Rate con not be less then 0")
#     else:
#         break
#
#
# total = principle * pow((1 + rate / 100), time)
# # print(f"Balance after {time} years {total :.2f}")
#




# my_time = int(input("Enter time in seconds : "))
# for x in range(my_time , 0 ,-1):
#     seconds = x % 60
#     minutes = int(x / 60) % 60
#     hours = int(x / 3600)
#
#     print(f"{hours:02}:{minutes:02}:{seconds:02}")
#
#     time.sleep(1)
#
# print("time's up")


# rows = int(input("enter a number of rows: "))
# columns = int(input("enter a number of columns: "))
# symbol = input("enter a number of symbol: ")
#
# for x in range(rows):
#     for y in range(columns):
#         print(symbol , end= " ")
#
#     print()


#
# foods = []
# prices = []
# total = 0
#
# while True:
#     food = input("which foods do you want? (for quit enter (q)): ")
#     if food.lower() == "q":
#         break
#     else:
#         price = float(input(f"price is $ {food}: "))
#         foods.append(food)
#         prices.append(price)
#
# for food in foods:
#     print(food , end= " ")
#
# for price in prices:
#     total += price
#
# print()
# print("----List of foods ----")
# print(f"total amount is ${total} ")
#
#

# team = [["rashid" , "nabi " , "shahidi"], ["babar" ,"muhammmad" , "shahdab"], ["virat" , "rokhit" ,"shami"]]
#
#
# print(team[1][1])
# for y in team:
#     for x in y:
#         print(x , end= " ")
#     print()



#quiz game in python
# questions = (    "who is the Afghanistan cricket team captain? " ,
#                  "who is the opening batsman in Afghanistan cricket team?",
#                  "who is the attack bowler in Afghanistan cricket team?")
#
#
# options = (("A: Nabi", "B: Rashid","C: Shahidi" , "D: Karim"),
#            ("A: Rahman Ullah", "B: Nabi","C: Naib" , "D: Darvesh"),
#            ("A: Riaz", "B: Rashid","C: Naib" , "D: Fazal"))
#
# answers = ("C" , "A" , "D")
# guesses = []
# scors = 0
# question_num = 0
#
# for question in questions:
#     print("___________________________________________________________________")
#     print(question)
#
#     for option in options[question_num]:
#         print(option)
#
#     guess = input("enter (A , B , C , D):  ").upper()
#     guesses.append(guess)
#
#     if guess == answers[question_num]:
#         scors += 1
#         print("CORRECT!")
#     else:
#         print("INCORRECT!")
#         print(f"{answers[question_num]} is correct answer ")
#
#     question_num += 1
#
#
# print("_____________________________________")
# print("               Result's              ")
# print("_____________________________________")
#
# print("answers  " , end= "")
# for answer in answers:
#     print(answer, end= " ")
# print()
#
# print("guesses  " , end= "")
# for guess in guesses:
#     print(guess, end= " ")
# print()
#
# scors = float(scors / len(questions) * 100)
# print(f"Your Scores is {scors :.2f} %")


#
#
# team_squads = {
#     "pak": ["Babar Azam", "Mohammad Rizwan", "Fakhar Zaman", "Shaheen Afridi",
#             "Haris Rauf", "Shadab Khan"],
#     "afg": ["Rashid Khan", "Mohammad Nabi", "Rahmanullah Gurbaz", "Hashmatullah Shahidi",
#             "Mujeeb Ur Rahman", "Najibullah Zadran"],
#     "ind": ["Virat Kohli", "Rohit Sharma", "KL Rahul", "Jasprit Bumrah",
#             "Ravindra Jadeja", "Hardik Pandya"],
#     "aus": ["Aaron Finch", "David Warner", "Steve Smith", "Pat Cummins",
#             "Glenn Maxwell", "Mitchell Starc"]
# }
#
# print(team_squads.get("afg"))


# fruits = {"apple " : 3.23,
#           "mango " : 4.35,
#           "banana " : 5.34,
#           "pineapple " : 6.34}
#
# yourList = []
# total = 0
#
# for key , value in fruits.items():
#     print(f"{key :10} : {value : .2f}")
#
# while True:
#     food = input("which fruits do you like (q for quit): ").lower()
#     if food == "q":
#         break
#
#     elif fruits.get(food) is not None:
#         yourList.append(food)
# print("__________________________")
#
# for food in yourList:
#     total += fruits.get(food)
#     print(food, end= " ")
#
# print()
# print(f"your total bill is ${total:.2f}")
#
#
#
# options = ['1' , '2' ,'3', '4']
# names = ("hangu " , "kohat " ,"Peshawar")
# name = random.choice(names)
# random.shuffle(options)
# print(options)


# def birthday(name,age):
#     print(f"Happy birthday to you ")
#     print(f"you are {age} year old ")
#     print(f"Happy birthday to {name} ")
#
#     print()
#
#
# birthday("shahid" , 22)
# birthday("Ahamd" , 23)
# birthday("khan" , 24)


def count(end ,start=1):
    for x in range(start , end+1):
        print(x)
        time.sleep(1)
    print("Done!")


count(10)



