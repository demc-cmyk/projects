import csv
import sys

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    infile = sys.argv[1]
    outfile = sys.argv[2]

    try:
        with open(infile, newline='') as bfile, open(outfile, 'w', newline='') as afile:
            reader = csv.DictReader(bfile)
            writer = csv.DictWriter(afile, fieldnames=["first", "last", "house"])
            writer.writeheader()

            for row in reader:
                last, first = row["name"].split(",")
                writer.writerow({
                    "first": first.strip(),
                    "last": last.strip(),
                    "house": row["house"]
                })
    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()
