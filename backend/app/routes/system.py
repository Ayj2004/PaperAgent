from flask import Blueprint, jsonify
from app.config import Config

system_bp = Blueprint("system", __name__)

@system_bp.route("/config", methods=["GET"])
def get_config():
    return jsonify({
        "code": 200,
        "data": {
            "dimensions": Config.DIMENSIONS,
            "weights": Config.LLM_WEIGHTS,
            "ndcg_threshold": Config.NDCG_THRESHOLD
        }
    })