import sys
from fpdf import FPDF


def main():
    name = input("Name: ").strip()
    pdf = FPDF(orientation="P", unit="mm", format="A4")
    pdf.add_page()
    pdf.set_font("helvetica", size=36)
    pdf.cell(0, 25, "CS50 Shirtificate", align="C", new_x="LMARGIN", new_y="NEXT")
    pdf.image("shirtificate.png", x=10, y=45, w=190)
    pdf.set_font("helvetica", size=22)
    pdf.set_text_color(255, 255, 255)
    pdf.text(x=58, y=140, txt=f"{name} took CS50")
    pdf.output("shirtificate.pdf")


if __name__ == "__main__":
    main()
