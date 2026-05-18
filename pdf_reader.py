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


def extract_text_from_pdf(pdf_path, output_file, buffer_size=1024*1024):
    """
    Extract text content from a PDF file and write it in chunks.
    
    Args:
        pdf_path: Path to the PDF file
        output_file: Open file handle to write to
        buffer_size: Size of buffer in bytes before flushing (default: 1 MB)
        
    Returns:
        Number of pages processed
    """
    try:
        reader = PdfReader(pdf_path)
        buffer = []
        buffer_bytes = 0
        pages_processed = 0
        
        for page_num, page in enumerate(reader.pages, 1):
            text = page.extract_text()
            if text.strip():
                buffer.append(text)
                buffer_bytes += len(text.encode('utf-8'))
                pages_processed += 1
                
                # Flush buffer when it reaches the size limit
                if buffer_bytes >= buffer_size:
                    output_file.write('\n'.join(buffer) + '\n')
                    output_file.flush()
                    print(f"  Processed {pages_processed} pages...", end='\r')
                    buffer = []
                    buffer_bytes = 0
        
        # Write remaining buffer
        if buffer:
            output_file.write('\n'.join(buffer) + '\n')
            output_file.flush()
        
        return pages_processed
    except Exception as e:
        output_file.write(f"Error reading PDF: {str(e)}\n")
        return 0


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
    
    # Open output file and process PDFs with streaming writes
    output_path = Path(args.output)
    try:
        with open(output_path, 'w', encoding='utf-8') as f:
            total_pages = 0
            
            for idx, pdf_file in enumerate(pdf_files, 1):
                print(f"Processing [{idx}/{len(pdf_files)}]: {pdf_file.name}")
                
                # Write file header
                f.write(f"// From file {pdf_file.name}\n\n")
                f.flush()
                
                # Extract and write text content in chunks
                pages = extract_text_from_pdf(pdf_file, f)
                total_pages += pages
                
                # Write separator
                f.write(f"\n{'-' * 80}\n\n")
                f.flush()
                
                print(f"  Completed {pdf_file.name} ({pages} pages)")
        
        print(f"\n✓ Successfully wrote output to: {output_path}")
        print(f"✓ Total files processed: {len(pdf_files)}")
        print(f"✓ Total pages extracted: {total_pages}")
    except Exception as e:
        print(f"Error writing output file: {str(e)}")
        sys.exit(1)


if __name__ == '__main__':
    main()
