# Images to PDF Converter

A powerful comma| Argument | Required | Description | Default | Options |
|----------|----------|-------------|---------|---------||
| `--path` | ✅ Yes | Path to directory containing image files (use double quotes) | - | Any valid directory path |
| `--outfile` | ✅ Yes | Output filename (without .pdf extension) | - | Valid filename string |
| `--extensions` | No | Image file extensions to include | `jpg jpeg png bmp` | `jpg`, `jpeg`, `png`, `bmp` |
| `--sort` | No | Sort order for images | `name` | `name`, `date` |
| `--pagesize` | No | PDF page size | `A4` | `A3`, `A4`, `A5`, `LETTER`, `LEGAL` |
| `--orientation` | No | Page orientation | `portrait` | `portrait`, `landscape` |
| `--outpath` | No | Output directory path (use double quotes) | Current directory | Any valid directory path |
| `--verbose`, `-v` | No | Enable verbose output | `False` | Flag option |ol that converts image files to PDF documents with extensive customization options. This tool supports multiple image formats, sorting options, page sizes, and orientations.

## Features

- ✅ **Multiple Image Formats**: Supports JPG, JPEG, PNG, and BMP files
- 📁 **Flexible Input**: Process entire directories of images
- 🔤 **Multiple Sorting Options**: Sort by filename or modification date
- 📄 **Various Page Sizes**: A3, A4, A5, Letter, Legal
- 🔄 **Orientation Control**: Portrait or landscape orientation
- ✅ **Comprehensive Validation**: Path length, filename, and format validation
- 🎯 **Smart Image Fitting**: Automatic scaling while maintaining aspect ratios
- 🔧 **Cross-Platform**: Works on Windows, macOS, and Linux
- 📊 **Progress Feedback**: Detailed logging and progress information

## ⚠️ Important Usage Notes

- **Always use double quotes** around file paths, especially when they contain spaces
- **Use `--outpath`** parameter to specify output directory (replaces `--output-path`)
- **Supported on Windows PowerShell** with proper quote handling

## Installation

1. **Clone or download this repository**
2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Dependencies

- **Pillow (PIL)**: For image processing and format conversion
- **ReportLab**: For PDF generation and layout

## Usage

### Basic Usage

```bash
python images_to_pdf.py --path "/path/to/images" --outfile mydocument
```

**Note:** Always use double quotes around file paths, especially when they contain spaces.

### Advanced Usage with All Options

```bash
python images_to_pdf.py --path "/path/to/images" --outfile vacation_photos --extensions jpg png --sort date --pagesize A4 --orientation landscape --outpath "/output/directory" --verbose
```

## Command Line Arguments

| Argument | Required | Description | Default | Options |
|----------|----------|-------------|---------|---------|
| `--path` | ✅ Yes | Path to directory containing image files | - | Any valid directory path |
| `--outfile` | ✅ Yes | Output filename (without .pdf extension) | - | Valid filename string |
| `--extensions` | No | Image file extensions to include | `jpg jpeg png bmp` | `jpg`, `jpeg`, `png`, `bmp` |
| `--sort` | No | Sort order for images | `name` | `name`, `date` |
| `--pagesize` | No | PDF page size | `A4` | `A3`, `A4`, `A5`, `LETTER`, `LEGAL` |
| `--orientation` | No | Page orientation | `portrait` | `portrait`, `landscape` |
| `--output-path` | No | Output directory path | Current directory | Any valid directory path |
| `--verbose`, `-v` | No | Enable verbose output | `False` | Flag option |

## Examples

### Example 1: Basic PDF Creation
```bash
python images_to_pdf.py --path "./photos" --outfile family_album
```
Creates `family_album.pdf` from all supported images in `./photos` directory.

### Example 2: Specific Extensions and Sorting
```bash
python images_to_pdf.py --path "C:\Pictures\Vacation" --outfile vacation --extensions jpg png --sort date
```
Creates PDF from only JPG and PNG files, sorted by modification date.

### Example 3: Custom Page Size and Orientation
```bash
python images_to_pdf.py --path "/home/user/scanned_docs" --outfile documents --pagesize LETTER --orientation landscape
```
Creates a PDF with Letter size pages in landscape orientation.

### Example 4: Full Control with Output Path
```bash
python images_to_pdf.py --path "./input_images" --outfile report --extensions png --sort name --pagesize A3 --orientation portrait --outpath "./output" --verbose
```
Complete control over all parameters with verbose output.

### Example 5: Windows Paths with Spaces (PowerShell)
```bash
python images_to_pdf.py --path "E:\My Documents\Family Photos" --outfile "family_memories" --outpath "D:\PDF Documents" --sort date --pagesize A4
```
Demonstrates handling paths with spaces on Windows using PowerShell.

## Validation and Error Handling

The tool includes comprehensive validation:

### Path Validation
- ✅ Checks path existence and accessibility
- ✅ Validates path length limits (Windows: 260 chars, Unix: 4096 chars)
- ✅ Ensures input path is a directory

### Filename Validation  
- ✅ Validates filename length (max 255 characters)
- ✅ Removes invalid characters (`<>:"/\|?*`)
- ✅ Automatically adds `.pdf` extension if missing

### Image Processing
- ✅ Converts all images to RGB format for PDF compatibility
- ✅ Scales images to fit page while maintaining aspect ratio
- ✅ Centers images on pages with proper margins
- ✅ Handles corrupted or invalid image files gracefully

## Technical Details

### Image Processing
- Images are automatically scaled to fit within page margins (1-inch margins)
- Aspect ratios are preserved during scaling
- Images are converted to RGB format for optimal PDF compatibility
- Temporary files are cleaned up automatically

### PDF Generation
- Each image becomes one page in the PDF
- Images are centered on pages
- High-quality JPEG compression (85%) is used for optimal file size
- ReportLab library ensures reliable PDF generation

### Memory Management
- Images are processed one at a time to minimize memory usage
- Temporary files are cleaned up immediately after use
- Suitable for processing large numbers of images

## Troubleshooting

### Common Issues

**"No image files found"**
- Check that the path exists and contains image files
- Verify the file extensions match the supported formats
- Ensure you have read permissions for the directory

**"Path too long"**
- Use shorter file paths
- On Windows, consider using mapped drives for deep directory structures

**"Permission denied"**
- Ensure you have write permissions to the output directory
- Check that the output file is not currently open in another application

**"Invalid filename"**
- Remove special characters from the filename
- Ensure the filename is not longer than 255 characters

### Getting Help

Run the script without arguments to see help:
```bash
python images_to_pdf.py
```

Use verbose mode for detailed processing information:
```bash
python images_to_pdf.py --path "./images" --outfile test --verbose
```

## Platform Compatibility

- **Windows**: Full support including PowerShell
- **macOS**: Full support
- **Linux**: Full support

## Contributing

Feel free to submit issues and enhancement requests!

## License

This project is open source and available under the MIT License.

---

**Need help?** Run `python images_to_pdf.py` without arguments to see the help message with usage examples.