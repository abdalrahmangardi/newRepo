adjective = input("Enter an adjective: ")
animal = input("Enter an animal: ")
verb_ing = input("Enter a verb ending in -ing: ")
place = input("Enter a place: ")
wholeNum = int(input("Enter a whole number: "))
concatenation = adjective + ' ' + animal
print("Here is your story:")
print(f"Once upon a time, a", concatenation,"was", verb_ing, 'in', place,'.' "It kept", verb_ing, f"for {wholeNum} hours",f"then, {wholeNum * 3} more hours!",'\n',"THE...END!")
