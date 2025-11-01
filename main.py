print("Team division placement for the new season")
print("How many teams to be placed:") #ask number of teams
num_Teams = int(input())
for x in range(num_Teams): #loop for number of teams needed to be placed
  print("Enter team name of team", x+1, ":")
  teamName = str(input())

  print("Enter previous division (1-7):")  #asking for previous division
  prev_div = int(input())
  while prev_div < 1 or prev_div > 7:  #re-enter division until it is valid
    if prev_div >= 8 or prev_div <= 0:  #if number is invalid
      print("Invalid division. Please enter a number between 1 and 7:")
      prev_div = int(input())

  played = 0
  wins = 0
  losses = 0
  ties = 0
  #ask information required to place the team
  print("How many games did you play this season?")
  played = int(input())
  print("How many games did you win this season?")
  wins = int(input())
  print("How many games did you lose this season?")
  losses = int(input())
  print("How many games did you tie this season?")
  ties = int(input())
  while played != wins + losses + ties:  #re-enter information until it is valid
    print("Invalid entry")  #if wins, losses and ties don't add up to played
    print("How many games did you win this season?")
    wins = int(input())
    print("How many games did you lose this season?")
    losses = int(input())
    print("How many games did you tie this season?")
    ties = int(input())

  print("Assigning points based on wins, losses and ties")

  points = 0

  if wins == played:  #if they won all games
    points += 10
  elif wins >= played / 2 or losses == 0:  #if won 50% or more games or lost none
    points += 7
  elif losses <= played / 2:  #if lost 50% or less games
    points += 5
  elif losses == played:  #if lost all games
    points -= 10
  elif losses >= played / 2:  #if lost 50% or more games
    points -= 7
  maxpoints = 10  #max points if they won all games

  new_div = prev_div
  moved_up = False
  if points == maxpoints:  #if points are equal to 10
    new_div -= 2  #subtract two to division
    moved_up = True
  elif points >= maxpoints / 2:  #if points are over or equal to 5
    new_div -= 1  #subtract one to division
    moved_up = True
  elif points == -maxpoints:  #if points are equal to -10
    new_div += 2  #add two to division
  elif points <= -maxpoints / 2:  #if points are less than or equal to -5
    new_div += 1  #add one to division

#printing new division
  if moved_up:  #if they moved up a division
   print(teamName, "moved up to division", new_div, "for the new season")
  elif new_div == prev_div:  #if they stayed in the same division
   print(teamName, "stayed in division", new_div, "for the new season")
  else:
    change = "moved down" #if they moved down a division
    print(teamName, "moved down to division", new_div, "for the new season")
