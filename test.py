def even_or_odd(number):
    if number % 2 == 0:
        return "Even"
    else:
        return "Odd"
print(even_or_odd(10))  # Output: Even

def temperature_check(temp):
    if temp > 30:
        return "Hot"
    elif temp < 15:
        return "Cold"
    else:
        return "Warm"
print(temperature_check(25))  # Output: Warm