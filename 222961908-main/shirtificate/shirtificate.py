from fpdf import FPDF

class PDF(FPDF):
    def __init__(self, name):
        super().__init__()
        self.add_page()

        # Titre
        self.set_font("helvetica", style="B", size=50)
        self.cell(0, 60, "CS50 Shirtificate", new_x="LMARGIN", new_y="NEXT", align="C")

        # Image
        self.image("shirtificate.png", w=self.epw)

        # Texte du nom (centré)
        self.set_font("helvetica", style="B", size=30)
        self.set_text_color(50, 255, 105)
        self.set_y(140)  # descendre à peu près sur le t-shirt
        self.cell(0, 10, f"{name} took CS50", align="C")

def main():
    name = input("Name: ")
    pdf = PDF(name)
    pdf.output("shirtificate.pdf")

if __name__ == "__main__":
    main()
