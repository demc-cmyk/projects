from pyfiglet import Figlet
import random as r
import sys

def main():
        figlet = Figlet()

        # You can then get a list of available fonts with code like this:
        liste_font=figlet.getFonts()
        if len(sys.argv)==1:
            font=r.choice(liste_font)

        elif  len(sys.argv)==3 and sys.argv[1] in ["-f" ,"--font"] :
            if sys.argv[2]  in liste_font:
                font=sys.argv[2]
            else:
                sys.exit("choisis un bon police")
        else:
             sys.exit("arguement invalid")
        figlet.setFont(font=font)
        choix=input("Input: ")
        print("Output: ")
        print(figlet.renderText(choix))


if __name__=='__main__':
    main()

