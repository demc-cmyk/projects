import inflect
import re
import sys
from datetime import date

def main():
    try:
        birth_date=input("Date of Birth: ")
        print(convert(get_date(birth_date)))
    except ValueError:
        sys.exit("Invalide date")

def get_date(birthday):
    pattern=r"^(\d{4})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01])$"
    if re.search(pattern,birthday) :
        years,months,days=birthday.split("-")
        return int(years),int(months),int(days)
    else:
        raise ValueError
def convert(birth_date):
    p = inflect.engine()
    today=date.today()
    year,month,day=birth_date
    birth=date(year,month,day)
    tim_bet=abs(today-birth)
    minutes = tim_bet.days * 24 * 60
    return f"{p.number_to_words(minutes, andword='').capitalize()} minutes"




if __name__ == "__main__":
    main()
