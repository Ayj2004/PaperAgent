from flask import Blueprint, request, jsonify
from app.services.ocr_service import ThesisMultimodalParser
from app.models.thesis import Thesis
from app import db
import os
import json

thesis_bp = Blueprint("thesis", __name__)

@thesis_bp.route("/upload", methods=["POST"])
def upload():
    file = request.files.get("file")
    student_id = request.form.get("student_id")
    if not file or not file.filename.endswith(".pdf"):
        return jsonify({"code": 400, "msg": "仅支持PDF文件"})

    upload_dir = "uploads"
    os.makedirs(upload_dir, exist_ok=True)
    filename = file.filename
    save_path = os.path.join(upload_dir, filename)
    file.save(save_path)

    parser = ThesisMultimodalParser(save_path)
    struct_data = parser.parse_all()

    json_path = save_path.replace(".pdf", ".json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(struct_data, f, ensure_ascii=False, indent=2)

    thesis = Thesis(
        student_id=student_id,
        title=filename,
        file_path=save_path,
        struct_json_path=json_path,
        status="parsed"
    )
    db.session.add(thesis)
    db.session.commit()

    return jsonify({"code": 200, "data": {"thesis_id": thesis.id, "struct_data": struct_data}})