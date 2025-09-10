def main():
    text=input("Input: ")
    voyelle=["A","E", "I", "O","U","a","e","i","o","u"]



def shorten(word):
    mot=""
    voyelle=["A","E", "I", "O","U","a","e","i","o","u"]
    for w in word:
        if w in voyelle:
            pass
        else:
            mot+=w
    return mot

if __name__=='__main__':
    main()
