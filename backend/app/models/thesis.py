from app import db
from datetime import datetime

class Thesis(db.Model):
    __tablename__ = "thesis"
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("user.id"))
    title = db.Column(db.String(255))
    file_path = db.Column(db.String(512))
    struct_json_path = db.Column(db.String(512))
    status = db.Column(db.String(20), default="pending")
    upload_time = db.Column(db.DateTime, default=datetime.now)