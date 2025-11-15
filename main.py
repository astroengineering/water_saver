def water_usage(days, liters_per_day):
    total = days * liters_per_day
    print(f"Total water used: {total} liters")
    if total > 500:
        print("Consider reducing your daily use!")
    else:
        print("Good job staying efficient!")

water_usage(30, 15)
