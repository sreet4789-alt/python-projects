import json as sreet
save_file =('hunter_data.json')
print("===================")
print("   HUNTER SYSTEM")
print("===================")
hunter_name =input('Enter Hunter Name: ')
hunter_rank=input('Enter Hunter Rank:')
try:
    with open(save_file,"r") as file:
        hunter_data=sreet.load (file)
    xp = hunter_data["xp"]
    completed_mission = hunter_data["completed_mission"]

    print("Previous progress loaded!")

except FileNotFoundError:
    xp = 0
    completed_mission = 0
    print("No previous save found!")
print('\n---Misson Board---')
print("E - 20 xp")
print('d - 50 xp')
print("c - 100 xp")
print('b - 150 xp')
print('a -250 xp')
print('s -500 xp')
mission_rank=input("chosse mission rank:").upper()
if mission_rank == "E":
    mission_reward = 20
elif mission_rank == "D":
    mission_reward = 50
elif mission_rank == "C":
    mission_reward = 100
elif mission_rank == "B":
    mission_reward = 150
elif mission_rank == "A":
    mission_reward = 250
elif mission_rank == "S":
    mission_reward = 500
else:
    mission_reward = 0
    print("Invalid mission rank!")
if mission_reward >0:
    xp=xp+mission_reward
    completed_mission=completed_mission + 1
    print('Misson completed!')
    print('Xp earned:',mission_reward)
    with open(save_file, "w") as file:
     sreet.dump({
          "xp": xp,
          "completed_mission": completed_mission
       }, file)
print('\n---HUNTER PROFILE---')
print('Name',hunter_name)
print('Rank',hunter_rank.upper())
print("Total XP",xp)
print('Misson completed',completed_mission)
