import random as r
def main():
    while True:
        try:
            level=int(input("Level: "))

            if level<=0:
                  raise ValueError
            break
        except ValueError:
              pass

    nom=r.randint(1,level)
    while True:
        try:
            guess=int(input("Guess: "))
            if guess>0:
                if guess<nom:
                    print("Too small!")
                elif guess>nom:
                    print("Too large!")
                else:
                    print("Just right!")
                    break
            else:
                raise ValueError
        except ValueError:
            pass


if __name__=='__main__':
    main()
