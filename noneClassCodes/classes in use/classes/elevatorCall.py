import elevator

gardiElevator = elevator.Elevator(0,10)
gardiElevator.go_down(5)
print(f'Floor is : {gardiElevator.get_floor()}')