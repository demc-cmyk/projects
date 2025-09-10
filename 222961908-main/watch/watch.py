import re

def main():
    print(parse(input("HTML: ")))

def parse(s):
    # accepte youtube.com/embed/... avec ou sans www
    pattern = r'<iframe.*src="https?://(?:www\.)?youtube\.com/embed/([a-zA-Z0-9]+)".*</iframe>'
    matche = re.search(pattern, s)
    if matche:
        return f"https://youtu.be/{matche.group(1)}"  # ID vidéo
    return None

if __name__ == "__main__":
    main()
