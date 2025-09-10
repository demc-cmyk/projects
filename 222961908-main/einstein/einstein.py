def main():

    myInt=int(input("m: "))
    E=masse_energy(myInt)
    print("E:",E)

def masse_energy(myInt):
    c=300000000
    return myInt*c*c

if __name__=='__main__':
    main()
