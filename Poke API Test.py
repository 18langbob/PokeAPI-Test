import requests

choice = ""
start = -10 #Ensures we get first 10 without risk of repetition
end = 0

while True:
    choice = input("Load a list of pokemon (Please type L) or search for a specific one (Please type S)?")
    if choice.upper() == "L" :
        choice = input("Load the next (N) 10 or previous (P) 10?")
        if choice.upper() == "N":
            start += 10
            end += 10
            for i in range(start,end):
                pokeRaw = requests.get("https://pokeapi.co/api/v2/pokemon/" + str(i+1))
                pokeData = pokeRaw.json()
                print(str(pokeData["id"]) + " " + pokeData["name"])
        elif choice.upper() == "P" and start > 0:
            start -= 10
            end -= 10
            for i in range(start,end):
                pokeRaw = requests.get("https://pokeapi.co/api/v2/pokemon/" + str(i+1))
                pokeData = pokeRaw.json()
                print(str(pokeData["id"]) + " " + pokeData["name"])
        elif choice.upper() == "P" and start <= 0:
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
            print("Height: " + str(pokeDataSearch["height"] * 10) + "cm")
            print("Weight: " + str(pokeDataSearch["weight"] / 10) + "kg")
            for t in pokeDataSearch["types"]:
                print(t["type"]["name"].capitalize())
        else:
            print("Pokemon not found!")
    else:
         print("Invalid response. Please ensure you type L or S here")
        
    
    