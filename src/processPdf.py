from src.pdfToImage import pdf_to_images
from src.preprocessImage import preprocess_image
from src.ocrExtraction import extract_text
from src.fieldExtraction import extract_fields
from src.validations import validate_data
import os

def process_pdf(pdf_path):
    results = []

    # STEP 1: Convert PDF to Images
    image_paths = pdf_to_images(pdf_path)

    for img_path in image_paths:
        # STEP 2: Preprocess Image
        processed_img = preprocess_image(img_path)
        # STEP 3: OCR Extraction
        text = extract_text(processed_img)
        # STEP 4: Field Extraction
        structured_data = extract_fields(text)
        # STEP 5: Validation
        validated_data = validate_data(structured_data)

        results.append(validated_data)

        # Cleanup temp image
        os.remove(img_path)

    return results