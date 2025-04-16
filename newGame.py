import random


class Inning:
    def __init__(self):  # constructor: (a special class function that call itself on/upon object creation)
        self.runs_list = []
        self.team_name = ""
        self.total_wicket = 0
        self.players = []
        print("************ Opposite Teams obj Created **************")

    # Getter for team_one_runs
    def get_runs_list(self):  # getter
        return self.runs_list

    # Getter for team_two_runs2
    def set_runs_list(self, runs_list):
        self.runs_list = runs_list

    # Getter for team_name
    def get_team_name(self):  # getter
        return self.team_name

    # Setter for team_name
    def set_team_name(self, team_name):
        self.team_name = team_name

    def get_total_wicket(self):  # getter
        return self.total_wicket

    def set_total_wicket(self, total_wicket):
        self.total_wicket = total_wicket

    def set_players(self, players):
        self.players = players

    def get_players(self):
        return self.players


# Define team squads
team_squads = {
    "pak": ["Babar Azam", "Mohammad Rizwan", "Fakhar Zaman", "Shaheen Afridi",
            "Haris Rauf", "Shadab Khan", "Imad Wasim", "Mohammad Hafeez",
            "Shoaib Malik", "Hasan Ali", "Asif Ali"],
    "afg": ["Rashid Khan", "Mohammad Nabi", "Rahmanullah Gurbaz", "Hashmatullah Shahidi",
            "Mujeeb Ur Rahman", "Najibullah Zadran", "Azmatullah Omarzai", "Ibrahim Zadran",
            "Naveen Ul Haq", "Fazalhaq Farooqi", "Rahmat Shah"],
    "ind": ["Virat Kohli", "Rohit Sharma", "KL Rahul", "Jasprit Bumrah",
            "Ravindra Jadeja", "Hardik Pandya", "Rishabh Pant", "Mohammed Shami",
            "Yuzvendra Chahal", "Bhuvneshwar Kumar", "Suryakumar Yadav"],
    "aus": ["Aaron Finch", "David Warner", "Steve Smith", "Pat Cummins",
            "Glenn Maxwell", "Mitchell Starc", "Josh Hazlewood", "Adam Zampa",
            "Marcus Stoinis", "Matthew Wade", "Mitchell Marsh"]
}

print("************ Choose Games **************")
game_Types = ["T10", "T20", "ODI"]
for y, game_Type in enumerate(game_Types, 1):
    print(f"{y}, {game_Type}")

choise_game = int(input("Choose Games: ")) - 1
if 0 <= choise_game < len(game_Types):
    choise_Team = game_Types[choise_game]
    print(f"You choosed {choise_Team} Game")

print("************ Choose Teams ***************")
teams = ["pak", "afg", "ind", "aus"]
for index, team in enumerate(teams, 1):
    print(f"{index}, {team.upper()}")

while True:
    try:
        choise_A = int(input("choose Team_A: ")) - 1
        if 0 <= choise_A < len(teams):
            team_A = teams[choise_A]
            print(f"Your choose, {team_A.upper()}")
            break
        else:
            print(f"Please enter 1 - {len(teams)} Numbers")
    except ValueError:
        print("Please enter a valid choice")

while True:
    try:
        choise_B = int(input("Choose Team_B: ")) - 1
        if 0 <= choise_B < len(teams):
            team_B = teams[choise_B]
            print(f"Your choose, {team_B.upper()}")
            if team_B != team_A:
                print("Good you select another team")
                break
            else:
                print(f"{team_A.upper()} is already selected")
        else:
            print(f"Please enter 1 - {len(teams)} Numbers")
    except ValueError:
        print("Please enter a valid choice")

print(team_A.upper(), "vs", team_B.upper())

# Display team squads
print(f"\n{team_A.upper()} Squad:")
for i, player in enumerate(team_squads[team_A], 1):
    print(f"{i}. {player}")

print(f"\n{team_B.upper()} Squad:")
for i, player in enumerate(team_squads[team_B], 1):
    print(f"{i}. {player}")

print("\n************ TOSS *************")
random_Number = random.randint(1, 2)
if random_Number == 1:
    print(f"{team_A.upper()} Won the toss")
else:
    print(f"{team_B.upper()} Won the toss")

print("********** Match Start ***************")
total_innings = 1

first_inning = Inning()
first_inning.set_team_name(team_A)
first_inning.set_players(team_squads[team_A])

second_inning = Inning()
second_inning.set_team_name(team_B)
second_inning.set_players(team_squads[team_B])

team_Name = first_inning if random_Number == 1 else second_inning
if choise_game == 0:
    balls = 1 * 6
elif choise_game == 1:
    balls = 2 * 6
else:
    balls = 5 * 6

while total_innings <= 2:  # just we need two innings
    total_wickets = 0
    total_runs = 0
    total_runs_list = []
    batsmen = [0, 1]  # Initial two batsmen (indices from players list)
    current_batsman = 0  # Index of current batsman in batsmen list

    current_inning = first_inning if total_innings == 1 else second_inning
    print(f"\n{current_inning.get_team_name().upper()} is batting")
    print(f"Opening batsmen: {current_inning.get_players()[batsmen[0]]} and {current_inning.get_players()[batsmen[1]]}")

    for ball in range(balls):

        random_Runs = random.randint(0, 6)
        if random_Runs == 0:
            print("Dot ball")
        elif random_Runs == 1:
            total_runs_list.append(1)
            print(f"{current_inning.get_players()[batsmen[current_batsman]]} scores 1 run")
            total_runs += 1
        elif random_Runs == 2:
            total_runs_list.append(2)
            print(f"{current_inning.get_players()[batsmen[current_batsman]]} scores 2 runs")
            total_runs += 2
        elif random_Runs == 3:
            total_runs_list.append(3)
            print(f"{current_inning.get_players()[batsmen[current_batsman]]} scores 3 runs")
            total_runs += 3
        elif random_Runs == 4:
            total_runs_list.append(4)
            print(f"{current_inning.get_players()[batsmen[current_batsman]]} hits a boundary! 4 runs")
            total_runs += 4
        elif random_Runs == 5:
            print(f"{current_inning.get_players()[batsmen[current_batsman]]} is out!")
            total_wickets += 1
            if total_wickets < 10:
                new_batsman = max(batsmen) + 1
                if new_batsman < len(current_inning.get_players()):
                    batsmen.append(new_batsman)
                    batsmen[current_batsman] = new_batsman
                    print(f"New batsman: {current_inning.get_players()[new_batsman]}")
        else:
            total_runs_list.append(6)
            print(f"{current_inning.get_players()[batsmen[current_batsman]]} hits a SIX!")
            total_runs += 6


    print("\n*****************************************")
    print(f"*********** {current_inning.get_team_name().upper()} Inning Details *****************")
    print(
        f"{current_inning.get_team_name().upper()} Total Runs {sum(total_runs_list)} with loss of {total_wickets} wickets")



    if total_innings == 1:
        choice = input("\nDo you want to continue to second inning (Y/N): ").lower()
        if choice != 'y':
            print("You do not want to continue the game. Bye.")
            break
        else:  # go to second innings
            total_innings += 1
    elif total_innings == 2:  # second innings completed
        total_innings += 1

first_innings_runs = sum(first_inning.get_runs_list())
first_innings_wickets = first_inning.get_total_wicket()
second_innings_runs = sum(second_inning.get_runs_list())
second_innings_wickets = second_inning.get_total_wicket()
difference = first_innings_runs - second_innings_runs

print("\n*****************************************************************")
print("****************** Match Details *****************")
print(
    f"Team {first_inning.get_team_name().upper()} scored {first_innings_runs} runs with {first_innings_wickets} wickets.")
print(
    f"Team {second_inning.get_team_name().upper()} scored {second_innings_runs} runs with {second_innings_wickets} wickets.")

print("\n**************** Match Results *******************")
if first_innings_runs > second_innings_runs:
    print(f"Team {first_inning.get_team_name().upper()} won the match by {abs(difference)} runs")
elif first_innings_runs < second_innings_runs:
    wickets_left = 10 - second_innings_wickets
    print(f"Team {second_inning.get_team_name().upper()} won the match by {wickets_left} wickets")
else:
    print("Match Tied")

print("\nThanks for playing the game!")