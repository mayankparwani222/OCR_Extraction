from src.processPdf import process_pdf
import json

if __name__ == "__main__":
    pdf_file = "pdfs/sample_exam.pdf"  # Replace with your file

    output = process_pdf(pdf_file)

    # Save JSON output
    with open("output.json", "w") as f:
        json.dump(output, f, indent=4)

    print("Processing Complete. Output saved to output.json")