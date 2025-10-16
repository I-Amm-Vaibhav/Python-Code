# capitals = {
#     "France" : "Paris",
#     "Germany" : "Berlin",
#     "England" : "London"
# }

# #Nested list in a dictionary
# travel_log = {
#     "France" : ["Paris", "Lille", "Dijon"],
#     "Germany" : ["Munich", "Berlin"]
# }

# print(travel_log["France"][1])


#Soft Bid Program
players_left = True
Bids = {}

while players_left:
    name = input("Enter the name of the Bidder: ")
    bid = int(input("Enter the bid amount in $: "))
    if name in Bids:
        print("Duplicate name found, bid not taken")
    else:
        Bids[name] = bid
    more_players = input("Are there any players more to bid? yes or no: ").lower()
    if(more_players == "no"):
        players_left = False

highest_bid = 0
player = ""
for key in Bids:
    if Bids[key] > highest_bid:
        highest_bid = Bids[key]
        player = key

print(f"The winner of the bid is {player} for a bid ${highest_bid}")