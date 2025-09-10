

"""
    9:00 AM to 5:00 PM
    9 AM to 5 PM
    9:00 AM to 5 PM
    9 AM to 5:00 PM"""


import re


def main():
    print(convert(input("Hours: ")))

def Conversion_AM_PM(hour,minute,period):

    if period.upper() == "AM":
        if hour == 12:  # 12 AM → 00
            hour = 0
    else:  # PM
        if hour != 12:  # 12 PM reste 12
            hour += 12

    # Retour au format HH:MM
    return f"{hour:02}:{minute:02}"

def convert(s):
    pattern=r"^([0-9]|1[0-2])(?:\:)?([0-5][0-9])? (AM|PM) to ([0-9]|1[0-2])(?:\:)?([0-5][0-9])? (AM|PM)$"
    match=re.search(pattern,s)
    if match:
        hour1, minute1, period1,hour2, minute2, period2 = match.groups()
        hour1 = int(hour1)
        minute1 = int(minute1) if minute1 else 0

        hour2 = int(hour2)
        minute2 = int(minute2) if minute2  else 0

        str1=Conversion_AM_PM(hour1,minute1,period1)
        str2=Conversion_AM_PM(hour2,minute2,period2)

        return str1 + " to " + str2
    else:
        raise ValueError




if __name__ == "__main__":
    main()
