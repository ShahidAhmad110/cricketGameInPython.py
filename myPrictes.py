import random

team = ["afg" , "pak" , "ind" , "aus"]
# for index in range(len(team)):
#     print(f"{index+1} , {team[index]}")
for x , teams in enumerate(team ,1):
    print(f"{x} , {teams.upper()}")

select_team = int(input("select team :")) -1
if 0 <= select_team < len(team):
    ssslected_team = team[select_team]
    print(f"you chosed {ssslected_team}")

print("**********************")
for index , teams in enumerate(team, start=3):
    print(f"{index} , {teams}")

print("*********************")

colors = ["red", "green", "blue"]
color_dict = {index: color for index , color in enumerate(colors, 100)}
print(color_dict)

print("*********************")

temperatures = [22.5, 19.8, 25.3, 18.9]
for day , temp in enumerate(temperatures, 1):
    status = "Ok" if temp >= 20 else "cold"
    print(f"day {day } , {temp}C , {status}")


print("********************")
run = random.randint(1, 10)
print(run)

counrity = ["afg" , "pak" , "ind" , "aus"]
choise = int(input("choise : ")) -1
team_choise = counrity [choise]
print(f"your choise is {team_choise}")


