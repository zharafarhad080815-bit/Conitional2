raining= input("Is it raining? (yes/no): ")
temperature = int(input("Enter the temperature in degrees Celsius: "))
if raining.lower() == "yes" and temperature < 20:
    print("It's a good day to stay indoors and read a book.")
elif raining.lower() == "no" and temperature > 25:
    print("It's a great day to go outside and enjoy the sunshine.")
elif raining.lower() == "yes" and temperature >= 20:
    print("It's a good day to watch a movie indoors.")
else:
    print("It's a moderate day. You can do either activity.")