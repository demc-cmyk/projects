import random
def main():
    level=get_level()
    questions=[(generate_integer(level),generate_integer(level)) for _ in range(10)]
    x,y=questions[0]
    i,t=0,1
    score:int=0
    while i<10:

        x,y=questions[i]
        print(f"{x} + {y} = ",end="")
        answer=int(input())
        if answer!=(x+y) and t<3:
            t+=1
            print("EEE")
        elif answer!=(x+y) and t==3:
            t=1
            i+=1
            print("EEE")
            print(f"{x} + {y} = {x+y} ")
        else:
             score+=1
             i+=1

    print(f"Score: {score}")


def get_level():
    while True:
        try:
            level=int(input("Level: "))
            if level  in [1,2,3]:
                break
            else:
                raise ValueError
        except ValueError:
            pass
    return level



def generate_integer(level):
     match level:
         case 1:
             a:int=random.randint(0,9)
             return a

         case 2:
             a:int=random.randint(10,99)
             return a

         case 3:
             a:int=random.randint(100,999)
             return a






if __name__=='__main__':
    main()
