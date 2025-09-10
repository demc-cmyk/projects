def main():
   dates= [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
    ]
   while True:
       try:
            entrer=input("Date: ").strip()
            if "/"  in entrer:
                m,d,a=entrer.split("/")
                if m.isdigit() and d.isdigit() and a.isdigit() and int(m)<=12 and int(d)<=31:
                    if len(m)==1 and len(d)==1:
                        print(f"{a}-0{m}-0{d}")
                        break

                    if len(m)==1 and len(d)==2:
                        print(f"{a}-0{m}-{d}")
                        break

                    if len(m)==2 and len(d)==1:
                        print(f"{a}-{m}-0{d}")
                        break
                    elif len(m)==2 and len(d)==2:
                        print(f"{a}-{m}-{d}")
                        break
            elif "," in entrer:
                md,a=entrer.split(",")
                m,d=md.split(" ")
                a=a.strip()
                if (m in dates) and d.isdigit() and int(d)<=31:
                    if dates.index(m)<9 and int(d)<10:
                        print(f"{a}-0{dates.index(m)+1}-0{d}")
                        break
                    elif dates.index(m)<9 and int(d)>=10:
                        print(f"{a}-0{dates.index(m)+1}-{d}")
                        break
                    elif dates.index(m)>=9 and int(d)<10:
                        print(f"{a}-{dates.index(m)+1}-0{d}")
                        break
                    elif dates.index(m)>=9 and int(d)>=10:
                        print(f"{a}-{dates.index(m)+1}-{d}")
                        break


                else:
                    raise ValueError
       except ValueError:
           pass





if __name__=="__main__":
    main()
