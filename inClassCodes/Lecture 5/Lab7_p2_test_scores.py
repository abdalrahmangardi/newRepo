total = 0
def get_scores(count):
    scores = [0] * count
    for i in range(len(scores)):
        score = int(input(f"Score #{i+1}: "))
        scores[i] = score
    return scores
def get_total(numbers): 
    global total
    total += numbers
    return total

def main():
    count = int(input("how many tests? "))
    
    list1 = get_scores(count)
    for i in range(len(list1)):
        total = get_total(list1[i])
    avg = total / count
    
    highest = max(list1)
    lowest = min(list1)
    print(f"Total: {total}")
    print(f"Average: {avg:.2f}")
    print(f"lowest: {lowest}")
    print(f"Highest: {highest}")
    list2 = []
    for i in range(len(list1)):
        if list1[i] >= avg:
            list2.insert(0,list1[i])
    print("Above average: ",end='')
    for i in range(len(list2)):
        print(f"{list2[i]}",end=' ')

main()
