def main():
    myOp=input("Expression: ").strip()
    a,op,b=myOp.split()
    a,b=int(a),int(b)
    if op=="+":
        z=a+b
        print(f"{z:.1f}")
    elif op=="-":
        z=a-b
        print(f"{z:.1f}")
    elif op=="*":
        z=a*b
        print(f"{z:.1f}")
    elif op=="/":
        if b!=0:
           z=a/b
           print(f"{z:.1f}")
        else:
            pass

main()
