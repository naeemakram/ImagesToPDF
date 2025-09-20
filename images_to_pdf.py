#!/usr/bin/env python3
"""
Images to PDF Converter

A command-line tool to convert image files to PDF documents with customizable options.
Supports various image formats (JPG, PNG, BMP) and provides sorting, sizing, and orientation options.
"""

import argparse
import os
import sys
from pathlib import Path
from datetime import datetime
from typing import List, Tuple
import logging

try:
    from PIL import Image
    from reportlab.pdfgen import canvas
    from reportlab.lib.pagesizes import A4, A3, A5, LETTER, LEGAL
    from reportlab.lib.units import inch, mm
except ImportError as e:
    print(f"Error: Required library not installed. {e}")
    print("Please run: pip install -r requirements.txt")
    sys.exit(1)

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s: %(message)s')
logger = logging.getLogger(__name__)

# Constants
SUPPORTED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.bmp'}
MAX_PATH_LENGTH = 260 if os.name == 'nt' else 4096  # Windows vs Unix path limits
MAX_FILENAME_LENGTH = 255

# Page size mappings
PAGE_SIZES = {
    'A4': A4,
    'A3': A3, 
    'A5': A5,
    'LETTER': LETTER,
    'LEGAL': LEGAL
}

ORIENTATIONS = ['portrait', 'landscape']
SORT_OPTIONS = ['name', 'date']


def validate_path(path: str, must_exist: bool = True) -> Path:
    """Validate and normalize file paths."""
    if not path:
        raise ValueError("Path cannot be empty")
    
    if len(path) > MAX_PATH_LENGTH:
        raise ValueError(f"Path too long. Maximum length: {MAX_PATH_LENGTH}")
    
    try:
        normalized_path = Path(path).resolve()
    except (OSError, ValueError) as e:
        raise ValueError(f"Invalid path format: {e}")
    
    if must_exist and not normalized_path.exists():
        raise ValueError(f"Path does not exist: {path}")
    
    return normalized_path


def validate_filename(filename: str) -> str:
    """Validate output filename."""
    if not filename:
        raise ValueError("Filename cannot be empty")
    
    if len(filename) > MAX_FILENAME_LENGTH:
        raise ValueError(f"Filename too long. Maximum length: {MAX_FILENAME_LENGTH}")
    
    # Remove invalid characters for Windows/Unix
    invalid_chars = '<>:"/\\|?*'
    if any(char in filename for char in invalid_chars):
        raise ValueError(f"Filename contains invalid characters: {invalid_chars}")
    
    return filename


def get_image_files(input_path: Path, extensions: List[str]) -> List[Path]:
    """Get all image files from the input directory with specified extensions."""
    if not input_path.is_dir():
        raise ValueError(f"Input path is not a directory: {input_path}")
    
    # Normalize extensions to lowercase with dots
    normalized_extensions = set()
    for ext in extensions:
        ext = ext.lower()
        if not ext.startswith('.'):
            ext = '.' + ext
        if ext in SUPPORTED_EXTENSIONS:
            normalized_extensions.add(ext)
    
    if not normalized_extensions:
        raise ValueError(f"No valid extensions provided. Supported: {', '.join(SUPPORTED_EXTENSIONS)}")
    
    # Find all matching image files
    image_files = []
    for file_path in input_path.iterdir():
        if file_path.is_file() and file_path.suffix.lower() in normalized_extensions:
            image_files.append(file_path)
    
    if not image_files:
        raise ValueError(f"No image files found with extensions: {', '.join(normalized_extensions)}")
    
    return image_files


def sort_files(files: List[Path], sort_by: str) -> List[Path]:
    """Sort files by the specified criteria."""
    if sort_by == 'name':
        return sorted(files, key=lambda x: x.name.lower())
    elif sort_by == 'date':
        return sorted(files, key=lambda x: x.stat().st_mtime)
    else:
        raise ValueError(f"Invalid sort option: {sort_by}. Use: {', '.join(SORT_OPTIONS)}")


def get_page_size(size_name: str, orientation: str) -> Tuple[float, float]:
    """Get page dimensions based on size and orientation."""
    if size_name.upper() not in PAGE_SIZES:
        raise ValueError(f"Invalid page size: {size_name}. Supported: {', '.join(PAGE_SIZES.keys())}")
    
    if orientation not in ORIENTATIONS:
        raise ValueError(f"Invalid orientation: {orientation}. Supported: {', '.join(ORIENTATIONS)}")
    
    width, height = PAGE_SIZES[size_name.upper()]
    
    if orientation == 'landscape':
        width, height = height, width
    
    return width, height


def create_pdf_from_images(image_files: List[Path], output_path: Path, page_size: Tuple[float, float]) -> None:
    """Create a PDF from a list of image files."""
    page_width, page_height = page_size
    
    logger.info(f"Creating PDF: {output_path}")
    logger.info(f"Page size: {page_width:.1f} x {page_height:.1f} points")
    
    # Create output directory if it doesn't exist
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    c = canvas.Canvas(str(output_path), pagesize=page_size)
    
    for i, image_path in enumerate(image_files, 1):
        logger.info(f"Processing image {i}/{len(image_files)}: {image_path.name}")
        
        try:
            # Open and process image
            with Image.open(image_path) as img:
                # Convert to RGB if necessary (for PDF compatibility)
                if img.mode != 'RGB':
                    img = img.convert('RGB')
                
                # Calculate scaling to fit page while maintaining aspect ratio
                img_width, img_height = img.size
                
                # Calculate scale factors for width and height
                scale_x = (page_width - 2 * inch) / img_width  # Leave 1 inch margin
                scale_y = (page_height - 2 * inch) / img_height
                
                # Use the smaller scale to ensure image fits completely
                scale = min(scale_x, scale_y)
                
                # Calculate final dimensions and centering
                final_width = img_width * scale
                final_height = img_height * scale
                
                x_offset = (page_width - final_width) / 2
                y_offset = (page_height - final_height) / 2
                
                # Save image temporarily for reportlab
                temp_image_path = output_path.parent / f"temp_image_{i}.jpg"
                img.save(temp_image_path, "JPEG", quality=85)
                
                # Add image to PDF
                c.drawImage(str(temp_image_path), x_offset, y_offset, 
                           width=final_width, height=final_height)
                
                # Clean up temporary file
                temp_image_path.unlink()
                
                # Add new page for next image (except for last image)
                if i < len(image_files):
                    c.showPage()
                    
        except Exception as e:
            logger.error(f"Error processing {image_path.name}: {e}")
            continue
    
    # Save the PDF
    c.save()
    logger.info(f"PDF created successfully: {output_path}")
    logger.info(f"Total pages: {len(image_files)}")


def main():
    """Main function with argument parsing and execution."""
    parser = argparse.ArgumentParser(
        description="Convert image files to PDF documents. NOTE: Use double quotes around all file paths.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s --path "/images" --outfile mydoc
  %(prog)s --path "C:\\Pictures" --extensions jpg png --sort date --pagesize A4 --orientation landscape
  %(prog)s --path "./photos" --outfile vacation_photos --sort name --pagesize LETTER --outpath "./output"
  %(prog)s --path "E:\\My Documents\\Scanned Images" --outfile reports --outpath "D:\\PDFs"
        """
    )
    
    parser.add_argument('--path', 
                       required=True,
                       help='Path to directory containing image files (use double quotes for paths with spaces)')
    
    parser.add_argument('--outfile',
                       required=True, 
                       help='Output filename (without .pdf extension)')
    
    parser.add_argument('--extensions',
                       nargs='+',
                       default=['jpg', 'jpeg', 'png', 'bmp'],
                       help=f'Image file extensions to include (default: jpg jpeg png bmp)')
    
    parser.add_argument('--sort',
                       choices=SORT_OPTIONS,
                       default='name',
                       help='Sort order for images (default: name)')
    
    parser.add_argument('--pagesize',
                       choices=list(PAGE_SIZES.keys()),
                       default='A4',
                       help='PDF page size (default: A4)')
    
    parser.add_argument('--orientation',
                       choices=ORIENTATIONS,
                       default='portrait',
                       help='Page orientation (default: portrait)')
    
    parser.add_argument('--outpath',
                       help='Output directory path in double quotes (default: current directory)')
    
    parser.add_argument('--verbose', '-v',
                       action='store_true',
                       help='Enable verbose output')
    
    # If no arguments provided, show help
    if len(sys.argv) == 1:
        parser.print_help()
        sys.exit(0)
    
    args = parser.parse_args()
    
    # Set logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    try:
        # Validate input path
        input_path = validate_path(args.path, must_exist=True)
        logger.info(f"Input path: {input_path}")
        
        # Validate output filename
        output_filename = validate_filename(args.outfile)
        if not output_filename.endswith('.pdf'):
            output_filename += '.pdf'
        
        # Determine output path
        if args.outpath:
            output_dir = validate_path(args.outpath, must_exist=False)
        else:
            output_dir = Path.cwd()
        
        output_path = output_dir / output_filename
        logger.info(f"Output path: {output_path}")
        
        # Get and sort image files
        logger.info(f"Searching for images with extensions: {args.extensions}")
        image_files = get_image_files(input_path, args.extensions)
        logger.info(f"Found {len(image_files)} image files")
        
        image_files = sort_files(image_files, args.sort)
        logger.info(f"Images sorted by: {args.sort}")
        
        # Get page dimensions
        page_size = get_page_size(args.pagesize, args.orientation)
        
        # Create PDF
        create_pdf_from_images(image_files, output_path, page_size)
        
        print(f"✅ PDF created successfully: {output_path}")
        print(f"📄 Pages: {len(image_files)}")
        print(f"📏 Page size: {args.pagesize} ({args.orientation})")
        
    except Exception as e:
        logger.error(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()