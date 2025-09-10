def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    if not(2<=len(s)<=6):
        return False
    if not(s[0].isalpha() and s[1].isalpha()):
        return False
    if not(s.isalnum()):
        return False
    for i,letter in enumerate(s):
        if letter.isdigit():
            if letter=='0':
                return False
            elif not(s[i:].isdigit()):
                return False
            break
    return True



if __name__=='__main__':
    main()
