def img_to_ascii(pixels_w, pixels_h):
    print("Converting 2D pixel luminance grid to ASCII mapping...")
    ascii_chars = "@%#*+=-:. "
    for r in range(pixels_h):
        row = ""
        for c in range(pixels_w):
            row += ascii_chars[(r + c) % len(ascii_chars)]
        print(row)

if __name__ == "__main__":
    img_to_ascii(30, 10)
