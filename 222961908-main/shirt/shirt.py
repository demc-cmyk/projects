from PIL import Image, ImageOps
import sys
import os

def main():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    elif len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

    infile = sys.argv[1]
    outfile = sys.argv[2]

    # Vérif extensions
    valid_ext = (".jpg", ".jpeg", ".png")
    if not infile.lower().endswith(valid_ext):
        sys.exit("Invalid input")
    if os.path.splitext(infile)[1].lower() != os.path.splitext(outfile)[1].lower():
        sys.exit("Input and output have different extensions")

    try:
        with Image.open(infile) as bImage, Image.open("shirt.png") as shirt:
            # Redimensionne l’image à la taille du T-shirt
            bImage = ImageOps.fit(bImage, shirt.size)
            # Applique le T-shirt par-dessus
            bImage.paste(shirt, shirt) # on peut ajouter la pposition du masque
            # Sauvegarde
            bImage.save(outfile)
    except FileNotFoundError:
        sys.exit("File does not exist")

if __name__ == "__main__":
    main()
