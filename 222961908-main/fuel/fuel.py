def main():
    while True:
        try:
            fraction = input("Fraction: ")
            print(gauge(convert(fraction)))
            break
        except (ValueError,ZeroDivisionError):
            continue


def convert(fraction:str):# de la forme "X/Y"
        while True:
            if "/" not in fraction:
                 raise ValueError

            try:
                x,y=fraction.strip().split("/")
                x,y=int(x),int(y)
            except ValueError:
                raise ValueError

            if y == 0:
                raise ZeroDivisionError

            if x < 0 or y < 0:
                raise ValueError

            if x > y:
                raise ValueError

            return round((x / y) * 100)





def gauge(percentage):
    if percentage<=1:
        return("E")
    elif 99<=percentage:

        return ("F")
    else:
        return (f"{percentage}%")


if __name__=="__main__":
    main()
