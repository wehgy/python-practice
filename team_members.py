team_a = ["Liam", "Olivia", "Noah"]
team_b = ["Emma", "Ava", "Sophia"]
everyone = team_a + team_b
print(everyone)
new_everyone = everyone.copy()
new_everyone.append("Mason")
new_everyone.remove("Olivia")
print("Total team members:", len(new_everyone))
print(sorted(new_everyone))