
print("===== Task 1: Find Maximum and Minimum =====")
temperature = [28, 32, 35, 29, 31, 27, 30]

# Assume first value as highest and lowest
highest = temperature[0]
lowest = temperature[0]

for temp in temperature:
    if temp > highest:
        highest = temp
    if temp < lowest:
        lowest = temp

print("Highest temperature:", highest, "°C")
print("Lowest temperature:", lowest, "°C")

print("\n===== Task 2: Count Hot Days =====")
temperatures = [28, 32, 35, 29, 31, 27, 30]

hot_days = 0

for temp in temperatures:
    if temp <= 30:
        continue
    hot_days += 1

print(f"Hot Days (>30°C): {hot_days}")

print("\n===== Task 3: Alert System =====")
temperatures = [28, 32, 35, 40, 31, 33, 30]

hot_days = 0

for day in range(len(temperatures)):
    temp = temperatures[day]
    
    if temp >= 40:
        print(f"Hot Days before alert: {hot_days}")
        print(f"Alert! Extreme temperature {temp}°C detected on Day {day + 1}")
        break
    
    if temp > 30:
        hot_days += 1