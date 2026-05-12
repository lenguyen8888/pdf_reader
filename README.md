# PDF Reader

A Python script to extract text content from PDF files, with special support for Berkeley Haas executive program transcripts.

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

## Berkeley Haas Program Support

This project includes consolidated transcripts from Berkeley Haas executive programs:

### Chief Operating Officer (COO) Program
- **27 modules total** (Modules 1-27)
- File patterns: `M1_Transcript.pdf` through `M12_Transcript.pdf`, and `Module 13 Video Transcripts.pdf` through `Module 27 Transcripts.pdf`
- Each module is automatically labeled with: `Berkeley Haas Chief Operating Officer Module ##`

### Chief Strategy Officer (CSO) Program
- **8 modules** (Modules 5, 14-19, 21)
- File patterns: `cso_m5_transcripts.pdf`, `cso_m14_transcripts.pdf` through `cso_m19_transcripts.pdf`, `cso_m21_transcripts.pdf`
- Each module is automatically labeled with: `Berkeley Haas Chief Strategy Officer Module ##`

### Consolidated Files

The project maintains consolidated transcript files in the `pdf_files/` directory:

- **`all_coo_trans.txt`**: Complete transcripts from all 35 modules (27 COO + 8 CSO)
- **`all_coo_cso_tran.txt`**: Alternative filename for the consolidated transcripts
  
Each module section in these files includes:
1. File marker: `// From file [original_filename]`
2. Program header: `Berkeley Haas Chief Operating Officer Module ##` or `Berkeley Haas Chief Strategy Officer Module ##`
3. Full transcript content with page numbers

## Features

- **PDF text extraction**: Extract text from single or multiple PDF files
- **Batch processing**: Process entire directories of PDF files
- **Custom output**: Specify output filename and location
- **Organized output**: Clear file markers and separators between documents
- **Berkeley Haas program support**: Automatic identification and labeling of COO and CSO module transcripts
- **Module numbering**: Consistent module numbering across different filename patterns

## Examples

```bash
# Extract text from a single PDF
python pdf_reader.py document.pdf

# Extract from all PDFs in current directory
python pdf_reader.py .

# Extract from all PDFs in a folder with custom output
python pdf_reader.py ./pdfs/ --output combined_text.txt

# Process Berkeley Haas transcript PDFs
python pdf_reader.py ./pdf_files/ --output all_coo_trans.txt
```

## Project Structure

```
pdf_reader/
├── pdf_reader.py           # Main extraction script
├── requirements.txt        # Python dependencies
├── README.md              # This file
└── pdf_files/             # Directory containing PDF files and outputs
    ├── all_coo_trans.txt      # Consolidated COO+CSO transcripts
    └── all_coo_cso_tran.txt   # Alternative consolidated transcript file
```
