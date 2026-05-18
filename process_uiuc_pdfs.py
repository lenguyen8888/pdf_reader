#!/usr/bin/env python3
"""
Process UIUC PDF files and create a combined transcript with custom titles.
"""
import os
import re
from pathlib import Path
from PyPDF2 import PdfReader


def parse_filename_for_title(filename):
    """
    Parse filename to extract class name and module number.
    
    Args:
        filename: Name of the PDF file
        
    Returns:
        Tuple of (class_name, module_num) or (None, None) if parsing fails
    """
    # Remove .pdf extension and clean up
    name = filename.replace('.pdf', '').replace('.PDF', '')
    
    # Pattern 1: "Class Name Module X Transcript" or "Class Name Module X Word Transcript"
    match = re.search(r'^(.+?)\s+Module\s+(\d+)', name)
    if match:
        class_name = match.group(1).strip()
        module_num = match.group(2)
        # Clean up class name
        class_name = class_name.replace('_', ' ')
        class_name = re.sub(r'\s+', ' ', class_name)
        return (class_name, module_num)
    
    # Pattern 2: "Module X Transcript - Class Name" or "Module X Transcript_Class Name"
    match = re.search(r'^Module\s+(\d+)\s+Transcript[\s_-]+(.+)$', name)
    if match:
        module_num = match.group(1)
        class_name = match.group(2).strip()
        # Clean up class name
        class_name = class_name.replace('_', ' ')
        class_name = re.sub(r'\s+', ' ', class_name)
        return (class_name, module_num)
    
    # Pattern 3: "Class-Name-Module-X" (hyphen-separated)
    match = re.search(r'^(.+?)-Module-(\d+)', name, re.IGNORECASE)
    if match:
        class_name = match.group(1).strip()
        module_num = match.group(2)
        # Replace hyphens with spaces
        class_name = class_name.replace('-', ' ')
        class_name = re.sub(r'\s+', ' ', class_name)
        return (class_name, module_num)
    
    return (None, None)


def extract_text_from_pdf(pdf_path):
    """
    Extract text content from a PDF file.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        Extracted text as string
    """
    try:
        reader = PdfReader(pdf_path)
        text_parts = []
        
        for page in reader.pages:
            text = page.extract_text()
            if text.strip():
                text_parts.append(text)
        
        return '\n'.join(text_parts)
    except Exception as e:
        return f"Error reading PDF: {str(e)}"


def process_uiuc_pdfs():
    """
    Process all PDF files in the uiuc_pdf directory.
    """
    # Set up paths
    pdf_dir = Path('/home/lengu/Projects/pdf_reader/pdf_files/uiuc_pdf')
    output_file = pdf_dir / 'all_uiuc_trans.txt'
    
    # Find all PDF files
    pdf_files = sorted(list(pdf_dir.glob('*.pdf')) + list(pdf_dir.glob('*.PDF')))
    
    if not pdf_files:
        print("No PDF files found!")
        return
    
    print(f"Found {len(pdf_files)} PDF files")
    
    # Process each PDF file
    with open(output_file, 'w', encoding='utf-8') as f:
        for idx, pdf_file in enumerate(pdf_files, 1):
            print(f"Processing [{idx}/{len(pdf_files)}]: {pdf_file.name}")
            
            # Parse filename for title
            class_name, module_num = parse_filename_for_title(pdf_file.name)
            
            if class_name and module_num:
                # Write custom title
                title = f"Univ Illinois Urbana Champaign {class_name} Module {module_num}"
                f.write(f"{title}\n")
                f.write(f"{'=' * len(title)}\n\n")
            else:
                # Fallback if parsing fails
                f.write(f"Univ Illinois Urbana Champaign - {pdf_file.name}\n")
                f.write(f"{'=' * 80}\n\n")
                print(f"  Warning: Could not parse filename: {pdf_file.name}")
            
            # Extract and write text content
            text = extract_text_from_pdf(pdf_file)
            f.write(text)
            f.write(f"\n\n{'-' * 80}\n\n")
            f.flush()
            
            print(f"  ✓ Completed {pdf_file.name}")
    
    print(f"\n✓ Successfully created: {output_file}")
    print(f"✓ Total files processed: {len(pdf_files)}")


if __name__ == '__main__':
    process_uiuc_pdfs()
