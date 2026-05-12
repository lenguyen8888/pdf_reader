# PDF Reader

A Python script to extract text content from PDF files.

## Installation

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Read a single PDF file

```bash
python pdf_reader.py path/to/file.pdf
```

### Read all PDFs from a directory

```bash
python pdf_reader.py path/to/directory/
```

### Specify custom output file

```bash
python pdf_reader.py path/to/directory/ --output my_output.txt
# or
python pdf_reader.py path/to/directory/ -o my_output.txt
```

## Output Format

The output file will contain text from all PDF files, with each file's content prefixed by:
```
// From file filename.pdf
```

Files are separated by a line of dashes for better readability.

## Examples

```bash
# Extract text from a single PDF
python pdf_reader.py document.pdf

# Extract from all PDFs in current directory
python pdf_reader.py .

# Extract from all PDFs in a folder with custom output
python pdf_reader.py ./pdfs/ --output combined_text.txt
```
