# SIMPLE VOTING SYSTEM USING PYTHON 

votes = {
    'BJP': 0,
    'CONGRESS': 0,
    'AAP': 0
}
while True:
    print("\nChoose Party:")
    print("1. BJP")
    print("2. Congress")
    print("3. AAP")

    vote = input("choose party:")

    if vote == "1":
        votes["BJP"] +=1
    elif vote =="2":
        votes["CONGRESS"] +=1
    elif vote == "3":
        votes["AAP"] +=1
    else:
        print("Invalid choice!")
        continue

    another = input("Another voter? (y/n):")
    if another.lower()=="n":
        break

total_votes = sum(votes.values())

print("\n----RESULTS--------")
print("Total Votes :", total_votes)
winner = max(votes, key = votes.get)
print("PARTY WON:",winner)

for party, count in votes.items():
    print(f"{party}: {count}")
