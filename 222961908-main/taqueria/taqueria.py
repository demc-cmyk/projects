def main():
    plats={
    "baja taco": 4.25,
    "burrito": 7.50,
    "bowl": 8.50,
    "nachos": 11.00,
    "quesadilla": 8.50,
    "super burrito": 8.50,
    "super quesadilla": 9.50,
    "taco": 3.00,
    "tortilla salad": 8.00
    }
    Total=0
    while True:
        try:

            plat=input("Item: ").strip().lower()
            if plat in plats:
                Total+=plats[plat]
                print(f"Total: ${Total:.2f}")
        except KeyError:
            pass
        except EOFError:
            break

if __name__=="__main__":
    main()
