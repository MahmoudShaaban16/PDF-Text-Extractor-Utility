# PDF Text Extractor

A simple and efficient command-line utility to extract text from PDF files. This tool processes PDF documents and outputs the extracted text to a text file, making it easy to work with PDF content in plain text format.

## Features

- 🚀 Simple command-line interface
- 📄 Extracts text from all pages in a PDF
- 💾 Automatic output file naming or custom output path
- 🌍 Supports UTF-8 encoding for international characters
- ⚡ Fast and lightweight
- 📝 Page-by-page text organization

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Install from Source

1. Clone this repository:
```bash
git clone https://github.com/yourusername/pdf-text-extractor.git
cd pdf-text-extractor
```

2. Install the package:
```bash
pip install -e .
```

This will install the `pdf-extract` command globally on your system.

### Install from PyPI (if published)

```bash
pip install pdf-text-extractor
```

## Usage

### Basic Usage

Extract text from a PDF file (creates output file with same name as input):

```bash
pdf-extract document.pdf
```

This will create `document.txt` in the same directory.

### Specify Output File

Extract text and specify a custom output file:

```bash
pdf-extract input.pdf -o output.txt
```

Or using the long form:

```bash
pdf-extract input.pdf --output custom_name.txt
```

### Full Path Support

Works with full file paths:

```bash
pdf-extract "C:\Users\Documents\report.pdf"
pdf-extract "/home/user/documents/report.pdf"
```

### Get Help

View all available options:

```bash
pdf-extract --help
```

## Examples

```bash
# Extract text from a PDF in the current directory
pdf-extract report.pdf

# Extract with custom output name
pdf-extract report.pdf -o report_text.txt

# Process a PDF from another directory
pdf-extract "C:\Documents\invoice.pdf" -o "C:\Output\invoice.txt"

# Extract text from a PDF with spaces in the name
pdf-extract "My Document.pdf"
```

## Output Format

The extracted text is organized by page:

```
--- Page 1 ---
[Text from page 1]

--- Page 2 ---
[Text from page 2]

...
```

## Dependencies

- [pypdf](https://github.com/py-pdf/pypdf) - PDF processing library

## Troubleshooting

### Command Not Found

If you get a "command not found" error after installation, you may need to add Python's Scripts directory to your PATH:

**Windows:**
1. Find your Python Scripts directory (usually `C:\Users\YourName\AppData\Local\Programs\Python\PythonXX\Scripts`)
2. Add it to your system PATH environment variable
3. Restart your terminal

**Linux/Mac:**
```bash
export PATH="$HOME/.local/bin:$PATH"
```

Add this line to your `~/.bashrc` or `~/.zshrc` to make it permanent.

### Permission Errors

If you encounter permission errors during installation, try:

```bash
pip install --user -e .
```

## Development

### Running Tests

```bash
python -m pytest tests/
```

### Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Author

Mahmoud Shaaban

## Acknowledgments

- Built with [pypdf](https://github.com/py-pdf/pypdf)
- Inspired by the need for simple PDF text extraction

## Support

If you encounter any issues or have questions, please [open an issue](https://github.com/yourusername/pdf-text-extractor/issues) on GitHub.
