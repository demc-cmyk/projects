from tabulate import tabulate
import csv
import sys
def main():
    tables=[]
    if len(sys.argv)==1:
        print("Too few command-line arguments")
    elif len(sys.argv)>2:
        print("Too many command-line arguments")
    else:
        if not (sys.argv[1]).strip().endswith('.csv'):
            sys.exit("Not a Python file")
        else:
            fichier=(sys.argv[1]).strip()

    # maintenant on va ouvrir le fichier
    try:
        with open(fichier) as csvfile:
            file=csv.reader(csvfile)
            for row in file:
                tables.append(row)
            print(tabulate(tables[1:],headers=tables[0], tablefmt="grid"))

    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__=="__main__":
    main()
