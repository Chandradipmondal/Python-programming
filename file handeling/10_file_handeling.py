source_code = r"C:\Users\chand\OneDrive\Pictures\Saved Pictures\photo1.jpg"
with open(source_code, 'rb') as f:
    with open("copy_image.jpg", 'wb') as ef:
        print(ef.write(f.read()))