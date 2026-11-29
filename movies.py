fav_movies = ["Chainsaw Man: Reze Arc", "Shutter Island", "Green Book"]
print("The movies:", fav_movies[0:])
print("First Movie:", fav_movies[0])
print("Last movie:", fav_movies[-1])
new_list = fav_movies.copy()
new_list.remove("Shutter Island")
new_list.insert(1, "Inception")
print("Updated list:", new_list)
