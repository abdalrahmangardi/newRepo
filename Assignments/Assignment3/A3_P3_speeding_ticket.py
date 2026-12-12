speedLimit = int(input("Enter the speed limit (km/h): "))
driverSpeed = int(input("Enter the driver's speed (km/h): "))



if driverSpeed > speedLimit:
    overTheSpeedLimit = driverSpeed - speedLimit
    print(f"Speeding! {overTheSpeedLimit} km/h over the limit. ")
    ticket = 50 + (overTheSpeedLimit//5) * 5 
    print(f"Fine: ${ticket:.2f} ")