def main():
    monTemp=input("What time is it? ").strip()
    temp=convert(monTemp)
    if 7.0<=temp<=8.0:
        print("breakfast time")
    elif 12.0<=temp<=13.0:
        print("lunch time")
    elif 18.0<=temp<=19.0:
        print("dinner time")
    else:
        pass

def convert(time):
    a,b=time.split(":")
    a,b=int(a),int(b)
    resultat=a+b/60
    return resultat


if __name__ == "__main__":
    main()
