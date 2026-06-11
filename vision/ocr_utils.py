import fitz
import easyocr

import easyocr

reader = easyocr.Reader(['en'])

import fitz
import easyocr

print("OK")

def extract_text_from_image(path):

    result = reader.readtext(path)

    txt = ""

    for r in result:
        txt += r[1] + "\n"

    return txt