import sys
from PIL import Image, ImageOps


def main():
    if len(sys.argv) != 3:
        sys.exit("Too few or too many command-line arguments")

    allowed = (".jpg", ".jpeg", ".png")
    input_path, output_path = sys.argv[1], sys.argv[2]
    if not input_path.lower().endswith(allowed) or not output_path.lower().endswith(allowed):
        sys.exit("Invalid file type")
    if input_path.rsplit(".", 1)[-1].lower() != output_path.rsplit(".", 1)[-1].lower():
        sys.exit("Input and output have different extensions")

    try:
        with Image.open("shirt.png") as shirt, Image.open(input_path) as photo:
            fitted = ImageOps.fit(photo, shirt.size)
            fitted.paste(shirt, mask=shirt if shirt.mode == "RGBA" else None)
            fitted.save(output_path)
    except FileNotFoundError:
        sys.exit("File does not exist")


if __name__ == "__main__":
    main()
