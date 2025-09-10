def main():
    saisie=input("camelCase: ").strip()
    print("snake_case: ",end="")
    for l in saisie:
        if l.isupper():
            print("_"+l.lower(),end="")
        else:
            print(l,end="")
    print()


main()
