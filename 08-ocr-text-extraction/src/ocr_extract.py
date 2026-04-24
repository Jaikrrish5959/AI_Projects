try:
    from PIL import Image
except ImportError:
    import Image

import pytesseract
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def recText(filename):
    text = pytesseract.image_to_string(Image.open(filename))
    return text

info = recText(os.path.join(BASE_DIR, 'data', 'TEST3.jpg'))
print(info)



file = open(os.path.join(BASE_DIR, 'data', 'New.txt'),"a")
file.write(info)
file.close()
print("Written Successful")
