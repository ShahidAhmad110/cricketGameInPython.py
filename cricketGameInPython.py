import random
from logging.config import stopListening
from turtledemo.penrose import start
from typing import overload



class Inning:
    def __init__(self): #constructor: (a special class function that call itself on/upon object creation)
        self.runs_list = []
        self.team_name = ""
        self.total_wicket = 0
        self.players = []
        self.tournaments = []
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

    def get_players(self):
        return self.players
    def set_players(self,players):
        self.players = players

    def set_tournament(self ,tournament):
        self.tournaments = tournament

    def get_tounament(self):
        return self.tournaments

team_squads = {
    "pak": ["Babar Azam", "Mohammad Rizwan", "Fakhar Zaman", "Shaheen Afridi",
            "Haris Rauf", "Shadab Khan"],
    "afg": ["Rashid Khan", "Mohammad Nabi", "Rahmanullah Gurbaz", "Hashmatullah Shahidi",
            "Mujeeb Ur Rahman", "Najibullah Zadran"],
    "ind": ["Virat Kohli", "Rohit Sharma", "KL Rahul", "Jasprit Bumrah",
            "Ravindra Jadeja", "Hardik Pandya"],
    "aus": ["Aaron Finch", "David Warner", "Steve Smith", "Pat Cummins",
            "Glenn Maxwell", "Mitchell Starc"]
}





print("************ Choose Games **************")
game_Types = ["T10", "T20", "ODI"]

for y , game_Type in enumerate(game_Types , 1):
    print(f"{y} , {game_Type}")

choise_game = int(input("Choose Games: " )) -1
if 0 <= choise_game < len(game_Types):
    choise_Team = game_Types [choise_game]
    print(f"You choosed  {choise_Team} Game ")

print("************ Choose  Teams ***************")
teams = list (team_squads.keys())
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

print(f"{team_A.upper()} Squad")
for i , playes in enumerate(team_squads [team_A] ,1):
    print(f"{i} {playes}")

print(f"{team_B.upper()} Squad")
for i , playe in enumerate(team_squads [team_B] ,1):
    print(f"{i} {playe}")


print("********** Match Start ***************")
total_innings = 1
# opposite_teams = {"team_one_runs": [], "team_two_runs": []}
first_inning = Inning()
first_inning.set_team_name(team_A)
first_inning.set_players(team_squads[team_A])

second_inning = Inning()
second_inning.set_team_name(team_B)
second_inning.set_players(team_squads[team_B])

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
    batsmen = [0 , 1]
    current_batsman = 0
    bowler = 0
    bowler_wicket = []
    bowler_index = [-1]



    current_inning = first_inning if total_innings == 1 else second_inning
    current_bowler = random_Number if first_inning == 1 else second_inning


    print(f"\n{current_inning.get_team_name().upper()} is batting")
    print(f"Opening batsmen: {current_inning.get_players()[batsmen[0]]} and {current_inning.get_players()[batsmen[1]]}")
    print(f"{current_bowler.get_players()[bowler_index[bowler]]} came to the attack")

    for over in range(balls):
        random_Runs = random.randint(0 , 6)
        if random_Runs == 0:
            print("Dot ball : ")

        elif random_Runs == 1:
            total_runs_list.append(1)
            print(f"{current_bowler.get_players()[bowler_index[-1]]} to {current_inning.get_players()[batsmen[current_batsman]]} Runs: 1 ")
            total_runs += 1
        elif random_Runs == 2:
            total_runs_list.append(2)
            print(f"{current_bowler.get_players()[bowler_index[-1]]} to {current_inning.get_players()[batsmen[current_batsman]]} Runs: 2 ")
            total_runs += 2
        elif random_Runs == 3:
            total_runs_list.append(3)
            print(f"{current_bowler.get_players()[bowler_index[-1]]} to {current_inning.get_players()[batsmen[current_batsman]]} Runs: 3 ")
            total_runs += 3
        elif random_Runs == 4:
            total_runs_list.append(4)
            print(f"{current_bowler.get_players()[bowler_index[-1]]} to {current_inning.get_players()[batsmen[current_batsman]]} Runs: 4 ")
            total_runs += 4
        elif random_Runs == 5:
            total_wickets += 1
            bowler_wicket.append(total_wickets)
            bowler += 1
            print(f"{current_inning.get_players()[batsmen[current_batsman]]} is out!")
            print(
                f"{current_bowler.get_players()[bowler_index [-1]]} got a wicket!")
            if total_wickets < 10:
                new_batsman = max(batsmen) + 1
                if new_batsman < len(current_inning.get_players()):
                    batsmen.append(new_batsman)
                    batsmen[current_batsman] = new_batsman
                    print(f"New batsman: {current_inning.get_players()[new_batsman]}")
        else:
            total_runs_list.append(6)
            print(f"{current_bowler.get_players()[bowler_index[-1]]} to {current_inning.get_players()[batsmen[current_batsman]]} Runs: 6")
            total_runs += 6

    current_inning = first_inning if total_innings == 1 else second_inning
    current_inning.set_runs_list(total_runs)
    current_inning.set_total_wicket(total_wickets)

    print("*****************************************")
    print(f"*********** {current_inning.get_team_name().upper()} Inning Details *****************")
    print( f" {current_inning.get_team_name().upper()} Total Runs {current_inning.get_runs_list()} whit loss of  Total Wickets {current_inning.get_total_wicket()}")
    print(f"{current_bowler.get_players()[bowler_index[-1]]} got Wicket {bowler}")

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