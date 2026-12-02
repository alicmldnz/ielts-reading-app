import pdfplumber
import sys
import os

pdf_path = sys.argv[1] if len(sys.argv) > 1 else 'IELTS Reading Test 310 – IELTS MASTER.pdf'

# Get PDF name without extension for output file naming
pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
output_file = f'{pdf_name}_extracted.txt'

with pdfplumber.open(pdf_path) as pdf:
    full_text = ""
    for page in pdf.pages:
        text = page.extract_text()
        if text:
            full_text += text + "\n"
    
    # Write to file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(full_text)
    
    print(f"Extracted {len(full_text)} characters")
    print(f"Output saved to: {output_file}")
    print("First 2000 characters:")
    print(full_text[:2000])

