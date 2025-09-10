import re
def main():
    print(count(input("Text: ")))


def count(s):
    nb = len(re.findall(r"\bum\b", s, flags=re.IGNORECASE))
    return nb



if __name__ == "__main__":
    main()
