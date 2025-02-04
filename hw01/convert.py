'''
This file provides a function to convert units
'''
def convert(string):
    '''
    converts the number and the unit to the appropriate value
    '''
    try:
        seperate = string.split()
        num = seperate[0]
        num = float(num)
        unit = seperate[1].lower()

        if len(seperate) != 2:
            return "invalid input"
        to_convert = {
            'lbs': (num * 0.453592, "kg"),
            'kg': (num / 0.453592, "lbs"),
            'f': ((num - 32) * (5/9), "C"),
            'c': (num * (9/5) + 32, "F"),
            'ft': (num * 0.3048, "m"),
            'm': (num / 0.3048, "ft"),
            'ac': (num * 43560, "sqft"),
            'sqft': (num / 43560, "ac"),
        }

        if unit in to_convert:
            new_value, new_unit = to_convert[unit]
            return f'{new_value:.2f} {new_unit}'
        return "invalid input"
    except ValueError:
        return "invalid input"
    except IndexError:
        return "invalid input"

if __name__ == "__main__":
    print(convert(input("input something")))
