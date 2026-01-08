import os
import sys
import argparse
from pypdf import PdfReader

def extract_text_from_pdf(pdf_path, output_txt_path):
    try:
        reader = PdfReader(pdf_path)
        with open(output_txt_path, 'w', encoding='utf-8') as f:
            for i, page in enumerate(reader.pages):
                text = page.extract_text()
                if text:
                    f.write(f"--- Page {i+1} ---\n")
                    f.write(text)
                    f.write("\n\n")
        print(f"Successfully extracted text to: {output_txt_path}")
        return True
    except Exception as e:
        print(f"Error extracting text: {e}", file=sys.stderr)
        return False

def main():
    parser = argparse.ArgumentParser(
        description='Extract text from PDF files',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Examples:
  pdf-extract input.pdf                    # Creates input.txt
  pdf-extract input.pdf -o output.txt      # Specify output file
  pdf-extract document.pdf --output text.txt
        '''
    )
    parser.add_argument('pdf_file', help='Path to the PDF file')
    parser.add_argument('-o', '--output', help='Output text file path (default: same name as PDF with .txt extension)')
    
    args = parser.parse_args()
    
    pdf_path = args.pdf_file
    
    if not os.path.exists(pdf_path):
        print(f"Error: PDF file not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)
    
    if args.output:
        output_path = args.output
    else:
        output_path = os.path.splitext(pdf_path)[0] + '.txt'
    
    print(f"Extracting text from: {pdf_path}")
    success = extract_text_from_pdf(pdf_path, output_path)
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
