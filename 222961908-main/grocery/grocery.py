def main():
    d={}
    while True:
        try:
            prod=input().strip().upper()
            if prod not in d:
                d[prod]=1
            else:
                d[prod]+=1
        except KeyError:
            pass
        except EOFError:
            d=dict(sorted(d.items()))
            for k in d:
                print(f"{d[k]} {k}")
            break

if __name__=="__main__":
    main()
