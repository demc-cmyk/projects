import emoji
def main():
        emojii=input("Input: ")
        if "_" in emojii:
            print("Output: ",end="")
            print(emoji.emojize(emojii,language='alias'))
        else:
            print("Output: ",end="")
            print(emoji.emojize(emojii, language='alias'))

if __name__=="__main__":
    main()

