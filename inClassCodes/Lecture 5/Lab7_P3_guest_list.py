guestList = []
guest = input('Guest name: ')
guestList.append(guest)
keepGoing = input("Add another guest? (y = yes):")



while keepGoing == 'y':
    guest = input('Guest name: ')
    guestList.append(guest)
    keepGoing = input("Add another guest? (y = yes):")

    

print(f"Number of guests: {len(guestList)}")
for i in range(len(guestList)):
    print(f'{i+1}. {guestList[i]}')

lookForWho = input('Who are you looking for? ')
if lookForWho in guestList:
    # print('1')
    print(f"{lookForWho} is number {guestList.index(lookForWho)} on the list")
else:
    print(f"{lookForWho} is not on the list") 
