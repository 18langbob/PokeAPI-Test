import requests

choice = ""
start = 0
end = 10

while True:
    choice = input("Load pokemon as list (Please type L) or search (Please type S)?")
    if choice.upper() == "L" :
        choice = input("Load the next (N) 10 or previous (P) 10?")
        if choice.upper() == "N":
            start += 10
            end += 10
            for i in range(start,end):
                pokeRaw = requests.get("https://pokeapi.co/api/v2/pokemon/" + str(i+1))
                pokeData = pokeRaw.json()
                print(str(pokeData["id"]) + " " + pokeData["name"])
        elif choice.upper() == "P" and start != 0:
            start -= 10
            end -= 10
            for i in range(start,end):
                pokeRaw = requests.get("https://pokeapi.co/api/v2/pokemon/" + str(i+1))
                pokeData = pokeRaw.json()
                print(str(pokeData["id"]) + " " + pokeData["name"])
        elif choice.upper() == "P" and start == 0:
            print("Invalid response. You are already at the beginning")
        else:
            print("Invalid response. Please ensure you type N or P here")
            
    elif choice.upper() == "S":
        choice = input("Search by Full Name (F) or ID Number (I)? : ")
        if choice.upper() == "F":
            choice = input("Please input the name of the pokemon you want: ")
        elif choice.upper() == "I":
            print("I guess")
        else:
            print("Invalid response. Please ensure you type F or I here")
    else:
         print("Invalid response. Please ensure you type L or S here")
        
    
    