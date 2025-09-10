def main():
    myString=input("file name: ").strip().lower()
    if myString[-4:]==".gif":
        print("image/gif ")
    elif myString[-4:]==".jpg":
        print("image/jpeg")
    elif myString[-5:]==".jpeg":
        print("image/jpeg")
    elif myString[-4:]==".png":
        print("image/png")
    elif myString[-4:]==".pdf":
        print("application/pdf ")
    elif myString[-4:]==".txt":
        print("text/plain ")
    elif myString[-4:]==".zip":
        print("application/zip")
    else:
        print("application/octet-stream")

main()
