# data = {"rohit":[100,20,121],"Virat":[90,98,78],"Kl":[151,89,7]}

# op:

# Score:

# Player Name : rohit
# Match 1:100
# Match 2:20
# Match 3:121

# toal : 241

# Player Name : rohit
# Match 1:100
# Match 2:20
# Match 3:121

# toal : 241


# Player Name : rohit
# Match 1:100
# Match 2:20
# Match 3:121

# toal : 241

# total score - 1000

data = {
    "rohit": [100, 20, 121],
    "Virat": [90, 98, 78],
    "Kl": [151, 89, 7]
}

print("Score:\n")

total_score = 0

for player, scores in data.items():
    print(f"Player Name : {player}")
    
    player_total = 0
    for i, score in enumerate(scores, start=1):
        print(f"Match {i}: {score}")
        player_total += score
    
    print(f"Total : {player_total}\n")
    
    total_score += player_total

print(f"Total Score - {total_score}")