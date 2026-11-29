team_list = ["alice", "bob", "charlie"]
team_set = {"alice", "bob", "charlie"}

# Add "diana" to both collections
team_list.append("diana")
team_set.add("diana")

# Remove "bob" from both collections
team_list.remove("bob")
team_set.remove("bob")

# Print both collections
print("Team list:", team_list)
print("Team set:", team_set)