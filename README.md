# Image Metadata Extractor

## Overview

The Image Metadata Extractor is a Python-based tool that extracts EXIF metadata from image files. It helps users inspect information stored inside images, such as camera details, timestamps, resolution, and GPS metadata (if available).

This project demonstrates the basics of digital forensics and metadata analysis.

## Features

* Reads EXIF metadata from images
* Displays camera information
* Shows image creation date and time (if available)
* Displays GPS metadata when present
* Supports multiple image formats
* Scans all supported images in a selected folder

## Technologies Used

* Python 3
* Pillow (PIL)

## Supported Image Formats

* JPG
* JPEG
* PNG
* TIFF

## Installation

Install the required library:

```bash
pip install -r requirements.txt
```

or

```bash
pip install Pillow
```

## How to Run

1. Open Command Prompt.
2. Navigate to the project folder.

```bash
cd IMAGE-METADATA-EXTRACTOR
```

3. Run the application.

```bash
py App.py
```

4. Enter the folder containing image files.

Example:

```text
Enter folder path containing images:
C:\Users\Pooja\Pictures
```

The program will display the available EXIF metadata for each supported image.

## Example Output

```text
📸 Metadata for: sample.jpg
--------------------------------------------------
Make: Canon
Model: EOS 1500D
DateTime: 2026:07:01 10:20:45
Software: Adobe Photoshop
GPSInfo:
Latitude: ...
Longitude: ...
```

## Future Improvements

* Export metadata to CSV
* Export metadata to JSON
* Extract metadata from videos
* Generate forensic reports
* Build a graphical user interface (GUI)

## Author

Pooja A
