#!/usr/bin/env python3
"""
PDF Reader - Extract text content from PDF files
"""
import argparse
import os
import sys
from pathlib import Path

try:
    from PyPDF2 import PdfReader
except ImportError:
    print("Error: PyPDF2 is not installed. Install it with: pip install PyPDF2")
    sys.exit(1)


def extract_text_from_pdf(pdf_path):
    """
    Extract all text content from a PDF file.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        Extracted text as a string
    """
    try:
        reader = PdfReader(pdf_path)
        text_content = []
        
        for page_num, page in enumerate(reader.pages, 1):
            text = page.extract_text()
            if text.strip():
                text_content.append(text)
        
        return '\n'.join(text_content)
    except Exception as e:
        return f"Error reading PDF: {str(e)}"


def find_pdf_files(path, name_filter=None):
    """
    Find all PDF files in the given path.
    
    Args:
        path: File or directory path
        name_filter: Optional string to filter filenames (case insensitive)
        
    Returns:
        List of PDF file paths
    """
    path_obj = Path(path)
    
    if not path_obj.exists():
        print(f"Error: Path '{path}' does not exist")
        sys.exit(1)
    
    if path_obj.is_file():
        if path_obj.suffix.lower() == '.pdf':
            if name_filter is None or name_filter.lower() in path_obj.name.lower():
                return [path_obj]
            else:
                print(f"Error: File '{path}' does not match filter '{name_filter}'")
                sys.exit(1)
        else:
            print(f"Error: '{path}' is not a PDF file")
            sys.exit(1)
    elif path_obj.is_dir():
        pdf_files = list(path_obj.glob('*.pdf')) + list(path_obj.glob('*.PDF'))
        
        # Apply name filter if provided
        if name_filter:
            pdf_files = [f for f in pdf_files if name_filter.lower() in f.name.lower()]
        
        if not pdf_files:
            filter_msg = f" matching '{name_filter}'" if name_filter else ""
            print(f"Warning: No PDF files{filter_msg} found in '{path}'")
        return sorted(pdf_files)
    else:
        print(f"Error: '{path}' is neither a file nor a directory")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Extract text content from PDF files and save to a text file.'
    )
    parser.add_argument(
        'path',
        help='Path to a PDF file or directory containing PDF files'
    )
    parser.add_argument(
        '--output', '-o',
        default='pdf_all.txt',
        help='Output text file name (default: pdf_all.txt)'
    )
    parser.add_argument(
        '--filter', '-f',
        help='Filter PDF files by name (case insensitive substring match)'
    )
    
    args = parser.parse_args()
    
    # Find all PDF files
    pdf_files = find_pdf_files(args.path, args.filter)
    
    if not pdf_files:
        print("No PDF files to process")
        sys.exit(0)
    
    print(f"Found {len(pdf_files)} PDF file(s)")
    
    # Process each PDF and collect output
    output_content = []
    
    for pdf_file in pdf_files:
        print(f"Processing: {pdf_file.name}")
        
        # Add file header
        output_content.append(f"// From file {pdf_file.name}")
        output_content.append("")
        
        # Extract and add text content
        text = extract_text_from_pdf(pdf_file)
        output_content.append(text)
        output_content.append("")
        output_content.append("-" * 80)
        output_content.append("")
    
    # Write to output file
    output_path = Path(args.output)
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write('\n'.join(output_content))
        print(f"\nSuccessfully wrote output to: {output_path}")
        print(f"Total files processed: {len(pdf_files)}")
    except Exception as e:
        print(f"Error writing output file: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
