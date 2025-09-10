import inflect

def main():
    p=inflect.engine()
    liste_nom=[]
    while True:
        try:
            name=input("Name: ")
            liste_nom.append(name)
        except EOFError:
            break
    print()
    print("Adieu, adieu, to "+p.join(liste_nom))





if __name__=='__main__':
    main()
