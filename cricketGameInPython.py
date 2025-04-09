import random
from logging.config import stopListening
from turtledemo.penrose import start
from typing import overload

class players:
    def __init__(self,name , role):
        self.name = name
        self.role = role

        def get_name(self):
            return self.name

        def get_role(self):
            return self.role

        def set_name(self,name):
            self.name = name

        def set_role(self,role):
            self.role = role

class Inning:
    def __init__(self): #constructor: (a special class function that call itself on/upon object creation)
        self.runs_list = []
        self.team_name = ""
        self.total_wicket = 0
        print("************ Opposite Teams obj Created **************")

    # Getter for team_one_runs
    def get_runs_list(self): #getter
        return self.runs_list

    # Getter for team_two_runs2
    def set_runs_list(self, runs_list):
        self.runs_list = runs_list

    # Getter for team_name
    def get_team_name(self): #getter
        return self.team_name

    # Setter for team_name
    def set_team_name(self, team_name):
        self.team_name = team_name

    def get_total_wicket(self):  # getter
        return self.total_wicket

    def set_total_wicket(self, total_wicket):
        self.total_wicket = total_wicket

print("************ Choose Games **************")
game_Types = ["T10" , "T20" , "ODI"]
for y , game_Type in enumerate(game_Types , 1):
    print(f"{y} , {game_Type}")

choise_game = int(input("Choose Games: " )) -1
if 0 <= choise_game < len(game_Types):
    choise_Team = game_Types [choise_game]
    print(f"You choosed  {choise_Team} Game ")

print("************ Choose  Teams ***************")
teams = ["pak" , "afg" , "ind" ,"aus" , "usa"]
for index, team  in enumerate(teams , 0):
    print(f"{index+1} , {team.upper()}")

while True :
    try:
        choise_A = int(input("choose  Team_A: ")) - 1
        if 0 <= choise_A < len(teams):
            team_A = teams[choise_A]
            print(f"Your choose ,{team_A.upper()}")
            break
        else:
            print(f"Please enter 1 - {len(teams)} Numbers")
    except ValueError:
        print("Please enter a valid choice")

while True:
    try:
        choise_B = int(input("Choose Team_B :")) - 1
        if 0 <= choise_B < len(teams) :
            team_B = teams[choise_B]
            print(f"Your choose ,{team_B.upper()}")
            if team_B != team_A:
                print(" good you select anther team ")
                break
            else:
                print(f"{team_A.upper()} is already selected : ")
        else:
            print(f"Please enter 1 - {len(teams)}  Numbers")
    except ValueError:
        print("Please enter a valid choice")


print(team_A.upper() , "vs" , team_B.upper())

print("************ TOSS *************")
random_Number = random.randint(1 , 2)
if random_Number == 1:
    print(f" {team_A.upper()} Won the toss ")
else:
    print(f" {team_B.upper()} Won the toss ")


print("********** Match Start ***************")
total_innings = 1
# opposite_teams = {"team_one_runs": [], "team_two_runs": []}
first_inning = Inning()
first_inning.set_team_name(team_A)

second_inning = Inning()
second_inning.set_team_name(team_B)


team_Name = first_inning if random_Number == 1 else second_inning
if choise_game  == 0:
    balls = 1 * 6
elif choise_game == 1:
    balls = 2 * 6
else:
    balls = 5 * 6

while total_innings <= 2: #just we need two innings

    total_wickets = 0
    over = choise_game
    total_runs = 0
    total_runs_list = []

    for over in range(balls):
        random_Runs = random.randint(0 , 6)
        if random_Runs == 0:
            print("you Loss a wicket : ")
            total_wickets += 1
            if total_wickets >= 10:
                print(" All out! Inning ended.")
                break
        elif random_Runs == 1:
            total_runs_list.append(1)
            print("Runs: 1 ")
            total_runs += 1
        elif random_Runs == 2:
            total_runs_list.append(2)
            print("Runs: 2 ")
            total_runs += 2
        elif random_Runs == 3:
            total_runs_list.append(3)
            print("Runs: 3 ")
            total_runs += 3
        elif random_Runs == 4:
            total_runs_list.append(4)
            print("Runs: 4 ")
            total_runs += 4
        elif random_Runs == 5:
            print("Yor loss a wicket : ")
            total_wickets += 1
            if total_wickets >= 10:
                print(" All out! Inning ended.")
                break
        else:
            total_runs_list.append(6)
            print("Runs: 6")
            total_runs += 6

    current_inning = first_inning if total_innings == 1 else second_inning
    current_inning.set_runs_list(total_runs)
    current_inning.set_total_wicket(total_wickets)

    print("*****************************************")
    print(f"*********** {current_inning.get_team_name().upper()} Inning Details *****************")
    print( f" {current_inning.get_team_name().upper()} Total Runs {current_inning.get_runs_list()} whit loss of  Total Wickets {current_inning.get_total_wicket()}")

    if total_innings == 1:
        choice = input("Do you want to second inning (Y / N): ").lower()
        if choice != 'y':
            print("You do not want to continue the game. Bye.")
            break
        else: #go to second innings
            total_innings += 1
            first_inning.set_runs_list(total_runs_list)
            total_runs = []
    elif total_innings == 2: #second innings completed
        total_innings += 1
        second_inning.set_runs_list(total_runs_list)
        print("Doing second innings")

first_innings_runs = sum(first_inning.get_runs_list())
first_innings_wickets = first_inning.get_total_wicket()
second_innings_runs = sum (second_inning.get_runs_list())
second_innings_wickets = second_inning.get_total_wicket()
difference = first_innings_runs - second_innings_runs
print("*****************************************************************")

print(" ****************** Match Details ***************** ")
print(f"Team {first_inning.get_team_name().upper()} scored {first_innings_runs} runs. {first_innings_wickets} wickets." )
print(f"Team {second_inning.get_team_name().upper()} scored {second_innings_runs} runs. {second_innings_wickets} wickets.")

print("**************** Match Results *******************")
if first_innings_runs > second_innings_runs:
    print(f"Team {first_inning.get_team_name().upper()} won the match. whit Difference: {abs(difference)} runs")
elif first_innings_runs < second_innings_runs:
    print(f"Team {second_inning.get_team_name().upper()} won the match. whit Difference: {abs(difference)} runs")
else:
    print("Match Tied")

print("Thanks for the game")