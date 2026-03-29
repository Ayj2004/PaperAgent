import fitz
import pytesseract
from PIL import Image
import re
from app.config import Config

pytesseract.pytesseract.tesseract_cmd = Config.TESSERACT_PATH

class ThesisMultimodalParser:
    def __init__(self, pdf_path):
        self.path = pdf_path

    def parse_all(self):
        doc = fitz.open(self.path)
        full_text = ""
        for page in doc:
            full_text += page.get_text()

        ocr_text = ""
        for page in doc:
            for img in page.get_images(full=True):
                xref = img[0]
                pix = fitz.Pixmap(doc, xref)
                pix.save("tmp.png")
                ocr_text += pytesseract.image_to_string(Image.open("tmp.png"), lang=Config.OCR_LANG)

        chapters = self.split_chapters(full_text)
        formulas = re.findall(r"\$.*?\$|\$\$.*?\$\$", full_text)
        tables = self.extract_tables(doc)
        codes = re.findall(r"```[\s\S]*?```", full_text)

        return {
            "title": self.path,
            "full_text": full_text,
            "ocr_text": ocr_text,
            "chapters": chapters,
            "formulas": formulas,
            "tables": tables,
            "codes": codes
        }

    def split_chapters(self, text):
        pattern = r"(摘要|ABSTRACT|第一章|第二章|第三章|第四章|结论|参考文献|致谢)"
        parts = re.split(pattern, text)
        chapters = {}
        for i in range(1, len(parts), 2):
            if i+1 < len(parts):
                chapters[parts[i]] = parts[i+1].strip()[:500]
        return chapters

    def extract_tables(self, doc):
        tables = []
        for page in doc:
            tabs = page.find_tables()
            for tab in tabs:
                tables.append(tab.extract())
        return tables