temperature = 50
is_raining = False
if not is_raining and temperature >= 65:
    print("Great day for a picnic!")
elif is_raining or temperature < 32:
    print("Better stay indoors today.")
else:
    print("You can go for a short walk.")