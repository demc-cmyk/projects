def main():
    text=input("Input: ")
    print("Output:", shorten(text))



def shorten(word):
        mot=""
        voyelle=["A","E", "I", "O","U","a","e","i","o","u"]
        for w in word:
            if w not in voyelle:
                mot+=w
        return mot

if __name__=='__main__':
    main()
