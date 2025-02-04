def convert(string):
    try:
        seperate = string.split()
        num = seperate[0]
        num = float(num)
        unit = seperate[1].lower()
        if unit == 'lbs':
            num *= 0.453592
            return f"{num:.2f} kg"
        elif unit == 'kg':
            num /= 0.453592
            return f"{num:.2f} lbs"
        elif unit == 'f':
            num = ((num -32) * (5/9))
            return f"{num:.2f} C"
        elif unit == 'c':
            num = ((num * (9/5)) + 32)
            return f"{num:.2f} F"
        elif unit == 'ft':
            num *= .3048
            return f"{num:.2f} m"
        elif unit == 'm':
            num  /= .3048
            return f"{num:.2f} ft"
        elif unit == 'ac':
            num *= 43560
            return f"{num:.2f} sqft"
        elif unit == 'sqft':
            num /= 43560
            return f"{num:.2f} ac"
        else:
            return "invalid input"
    except Exception as e:
        return(f"invalid input: {e}")    


if __name__ == "__main__":
    print(convert(input("input something")))