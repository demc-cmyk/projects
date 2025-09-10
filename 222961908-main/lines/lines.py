import sys

def main():
    # tester si il y'a un argument

    if len(sys.argv)==1:
        print("Too few command-line arguments")
    elif len(sys.argv)>2:
        print("Too many command-line arguments")
    else:
        if not (sys.argv[1]).strip().endswith('.py'):
            sys.exit("Not a Python file")
        else:
            fichier=(sys.argv[1]).strip()

    # maintenant on va ouvrir le fichier
    try:
        with open(fichier) as file:
            conteur=0
            for line in file:
                if not (line.lstrip().startswith("#")) and len(line.strip())!=0:
                    conteur+=1
            print(conteur)

    except FileNotFoundError:
        sys.exit("File does not exist")



if __name__=='__main__':
    main()
