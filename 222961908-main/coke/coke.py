def main():
    due=50
    while due>0:
         print((f"Amount Due: {due}"))
         coin_insert=int(input("Insert Coin: "))
         if coin_insert==5 or coin_insert==10 or coin_insert==25:
              due-=coin_insert
         else:
              pass
    print(f"Change Owed: {abs(due)}")
main()
