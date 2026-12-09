import requests

choice = ""
start = -10 #Ensures we get first 10 without risk of repetition
end = 0
print("To view an individual pokemon, use the search function!")
while True:
    choice = input("Load a list of pokemon (Please type L) or search for a specific one (Please type S)?")
    if choice.upper() == "L" :
        choice = input("Load the next (N) 10 or previous (P) 10?")
        if choice.upper() == "N":
            start += 10
            end += 10
            print("Loading...")
            for i in range(start,end):
                pokeRaw = requests.get("https://pokeapi.co/api/v2/pokemon/" + str(i+1))
                pokeData = pokeRaw.json()
                print(str(pokeData["id"]) + " " + pokeData["name"])
        elif choice.upper() == "P" and start > 0:
            start -= 10
            end -= 10
            print("Loading...")
            for i in range(start,end):
                pokeRaw = requests.get("https://pokeapi.co/api/v2/pokemon/" + str(i+1))
                pokeData = pokeRaw.json()
                print(str(pokeData["id"]) + " " + pokeData["name"])
        elif choice.upper() == "P" and start <= 0: #error handler
            print("Invalid response. You are already at the beginning")
        else:
            print("Invalid response. Please ensure you type N or P here")
            
    elif choice.upper() == "S":
        choice = input("Please input the name or ID number of the pokemon you want: ")
        pokeRawSearch = requests.get("https://pokeapi.co/api/v2/pokemon/" + choice)
        if pokeRawSearch.status_code == 200: #ensure we get a valid search qurey
            pokeDataSearch = pokeRawSearch.json()
            print("Name: " + pokeDataSearch["name"].capitalize()) #Different variable name for search function to prevent bugs when using list mode afterwards
            print("ID: " + str(pokeDataSearch["id"]))
            print("Height: " + str(pokeDataSearch["height"] * 10) + "cm") #height and weight require manipulation as
            print("Weight: " + str(pokeDataSearch["weight"] / 10) + "kg") #they aren't stored natively as cm and kg
            
            for pokeType in pokeDataSearch["types"]: #for loop used in case of 2 types
                print(pokeType["type"]["name"].capitalize()) 
            for pokeStat in pokeDataSearch["stats"]:
                print(pokeStat["stat"]["name"].capitalize() + ": " + str(pokeStat["base_stat"]))
        else:
            print("Pokemon not found!")
    else:
         print("Invalid response. Please ensure you type L or S here")
        
    
    