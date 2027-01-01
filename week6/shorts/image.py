from PIL import Image
from PIL import ImageFilter


def main():
    # Case 1
    img = Image.open("in.jpeg")
    # Need to close img after opening
    img.close()

    # Case 2 (without worrying closing after opening)
    with Image.open("in.jpeg") as img:
        # Get img size and img format (jpg, png,e tc)
        print(img.size)
        print(img.format)
        # Setting degrees to rotate
        img = img.rotate(180)
        # Adding blur filter to img
        img = img.filter(ImageFilter.BLUR)
        # Another filter, find edges of img (turn pic to outline drawing)
        img = img.filter(ImageFilter.FIND_EDGES)
        # Save img with specific filename
        img.save("out.jpeg")


if __name__ == "__main__":
    main()
