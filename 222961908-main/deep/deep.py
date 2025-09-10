def main():
    myString=input("What is the Answer to the Great Question of Life, the Universe, and Everything? ").lower().strip()
    test(myString)

def test(myString):
    if myString=="42" :
        print("Yes")
    elif myString=="forty-two":
         print("Yes")

    elif myString=="forty two":
         print("Yes")
    else:
        print("No")

main()
