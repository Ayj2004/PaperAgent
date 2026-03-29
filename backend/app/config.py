import os

class Config:
    SECRET_KEY = "thesis-evaluation-2026"
    DEBUG = True

    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://root:123456@localhost:3306/thesis_evaluation"
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../uploads")
    ALLOWED_EXTENSIONS = {"pdf"}
    MAX_CONTENT_LENGTH = 100 * 1024 * 1024

    TESSERACT_PATH = r"C:\Program Files\Tesseract-OCR\tesseract.exe"
    OCR_LANG = "chi_sim+eng"

    LLM_MODELS = ["DeepSeek", "Qwen"]
    LLM_WEIGHTS = [0.5, 0.5]
    NDCG_THRESHOLD = 0.85
    DIMENSIONS = ["技术实现", "学术规范", "创新价值", "结构完整性"]