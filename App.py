from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS
import os

def get_exif_data(image_path):
    try:
        image = Image.open(image_path)
        exif_data = image._getexif()
        
        if not exif_data:
            print("No EXIF data found in this image.")
            return
        
        print(f"\n📸 Metadata for: {os.path.basename(image_path)}")
        print("-" * 60)
        
        for tag_id, value in exif_data.items():
            tag = TAGS.get(tag_id, tag_id)
            if tag == "GPSInfo":
                gps_info = {}
                for t in value:
                    gps_tag = GPSTAGS.get(t, t)
                    gps_info[gps_tag] = value[t]
                print(f"{tag}: {gps_info}")
            else:
                print(f"{tag}: {value}")
                
    except Exception as e:
        print(f"Error reading {image_path}: {e}")

# Main Program
if __name__ == "__main__":
    folder = input("Enter folder path containing images: ").strip()
    
    if not os.path.exists(folder):
        print("❌ Folder not found!")
    else:
        found = False
        for file in os.listdir(folder):
            if file.lower().endswith(('.jpg', '.jpeg', '.png', '.tiff')):
                get_exif_data(os.path.join(folder, file))
                found = True
        if not found:
            print("No image files found in the folder.")