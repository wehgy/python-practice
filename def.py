players = ["abby", "bill", "cathy", "dave", "eve"]
wins = [8, 13, 15, 5, 3]

for number, (player, win) in enumerate(zip(players, wins), start=1):
    print(f"{number}. {player}: {win}")