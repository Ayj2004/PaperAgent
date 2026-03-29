from app import db
from datetime import datetime

class EvaluationResult(db.Model):
    __tablename__ = "evaluation_result"
    id = db.Column(db.Integer, primary_key=True)
    thesis_id = db.Column(db.Integer, db.ForeignKey("thesis.id"))
    tech_score = db.Column(db.Float)
    academic_score = db.Column(db.Float)
    innovation_score = db.Column(db.Float)
    structure_score = db.Column(db.Float)
    final_score = db.Column(db.Float)
    ndcg = db.Column(db.Float)
    suggestions = db.Column(db.Text)
    problem_details = db.Column(db.Text)
    evaluate_time = db.Column(db.DateTime, default=datetime.now)