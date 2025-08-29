from PIL import Image

def encrypt_decrypt_image(input_path, output_path, key):
    img = Image.open(input_path).convert("RGB")  # Force RGB mode
    pixels = img.load()

    for i in range(img.size[0]):
        for j in range(img.size[1]):
            r, g, b = pixels[i, j]
            pixels[i, j] = ((r ^ key) % 256, (g ^ key) % 256, (b ^ key) % 256)

    img.save(output_path)
    print(f"Image saved at {output_path}")

# ---------- MAIN PROGRAM ----------
if __name__ == "__main__":
    input_file = input("Enter the input image filename (with extension, e.g., myphoto.jpg): ")
    output_file = input("Enter the output filename (e.g., encrypted.png): ")
    key = int(input("Enter the key (any number, e.g., 50): "))

    encrypt_decrypt_image(input_file, output_file, key)
