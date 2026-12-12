hour = int(input("Enter the hour (0-23): "))
if hour >=5 and hour <=11:
    print("Good morning")
elif hour >=12 and hour <=16:
    print("Good afternoon")
elif hour >=17 and hour <=20:
     print("Good evening")
elif (hour >=21 and hour <=23) and (hour >=4 and hour <=0):
    print("Good night")     
else: 
    print("Invalid hour")