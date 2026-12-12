kWh = float(input("Enter electricity used this month (kWh): "))

if kWh < 0:
    print("Invalid reading: usage cannot be negative.")
elif kWh > 0 and kWh <= 100:
    print(f"Units used: {kWh} kWh")
    bill = kWh * 0.10
elif kWh > 100 and kWh <= 300:
    print(f"Units used: {kWh} kWh")
    bill = (100 * 0.10) + (200 * 0.15)
elif kWh > 300:
    print(f"Units used: {kWh} kWh")
    bill = (100 * 0.10) + (200 * 0.15) + (kWh * 0.20)

print(f"Amount due: ${bill:.2f}")