destination = input("Destination (domestic/international): ")
pkgWeight = float(input("Package weight in kg: "))

if destination != "domestic" and destination != "international":
    print("Unknown destination. Please type domestic or international.")
elif  destination == "domestic":
    if pkgWeight > 0 and pkgWeight <= 2:
        print(f"Domestic shipping: ${5:.2f}")
    elif pkgWeight > 2 and pkgWeight <= 10:
        print(f"Domestic shipping: ${12.5:.2f}")
    elif pkgWeight > 10:
        print(f"Domestic shipping: ${20:.2f}")
else:
    if pkgWeight > 0 and pkgWeight <= 2:
        print(f"International shipping: ${15:.2f}")
    elif pkgWeight > 2 and pkgWeight <= 10:
        print(f"International shipping: ${35:.2f}")
    elif pkgWeight > 10:
        print(f"International shipping: ${60:.2f}")        

    
