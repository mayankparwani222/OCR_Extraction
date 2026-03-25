from pdf2image import convert_from_path

def pdf_to_images(pdf_path):
    images = convert_from_path(
        pdf_path,
        poppler_path=r"C:\poppler\Library\bin"
    )

    img_list = []
    for i, img in enumerate(images):
        img_path = f"page_{i}.png"
        img.save(img_path, "PNG")
        img_list.append(img_path)

    return img_list