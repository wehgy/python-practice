titles = ["Daylight", "Coastline", "Paper Planes", "Open Road"]
durations = ["3:12", "4:05", "2:58", "3:47"]
bonus_titles = ["Reprise", "Hidden Gem", "Encore"]
bonus_durations = ["2:40", "3:30", "4:15"]

print("Main album:")
for number, (title, duration) in enumerate(zip(titles, durations), start=1):
    print(f"{number}. {title} ({duration})")
print("Bonus tracks:")
for number, (title, duration) in enumerate(zip(bonus_titles, bonus_durations), start=5):
    print(f"{number}. {title} ({duration})")