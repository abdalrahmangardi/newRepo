class Elevator:
    def __init__ (self,start_floor,max_floor):
        self.__currentFloor = start_floor
        self.__maxFloor = max_floor

    def go_up (self,floors):
        # if floors <= __maxFloor:
        if (self.__currentFloor + floors) <= self.__maxFloor:
            self.__currentFloor += floors
        else: 
            print('Error: Exceeds top floor.')

    def go_down (self,floors):
        if (self.__currentFloor - floors) >= 0:
            self.__currentFloor -= floors
        else: 
            print('Error: cannot go below ground floor.')

    def get_floor(self):
        return self.__currentFloor

def main():
    print("Enter the top floor and the starting/current floor")
    topFloor = int(input("Enter the building top floor: "))
    currentFloor = int(input("Enter the starting floor: "))

    MyElevator = elevator.Elevator(currentFloor,topFloor)

    goUpNumberOfFloors = int(input("Go up by how many floors? : "))
    MyElevator.go_up(goUpNumberOfFloors)
    print(f"You are now on floor {MyElevator.get_floor()}")

    goDownNumberOfFloors = int(input("Go down by how many floors? : "))
    MyElevator.go_down(goDownNumberOfFloors)
    print(f"You are now on floor {MyElevator.get_floor()}")

if __name__ == '__main__':
    main()