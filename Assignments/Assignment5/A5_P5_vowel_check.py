lowerCaseLetter = input("Enter a lowercase letter: ")
if lowerCaseLetter == 'a' or lowerCaseLetter == 'e' or lowerCaseLetter == 'i' or lowerCaseLetter == 'o' or lowerCaseLetter == 'u':
    print(f"{lowerCaseLetter} is a vowel.")
elif lowerCaseLetter == 'y':
    print(f"{lowerCaseLetter} is sometimes a vowel.")    
else: 
    print(f"{lowerCaseLetter} is a constant.")    