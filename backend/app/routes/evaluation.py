from flask import Blueprint, request, jsonify
from app.services.agent_service import MultiAgentEvaluator
from app.services.fusion_service import ScoreFusion
from app.services.suggestion_service import SuggestionService
from app.services.visualize_service import VisualizeService
from app.models.evaluation import EvaluationResult
from app.models.thesis import Thesis
from app import db
import json

evaluation_bp = Blueprint("evaluation", __name__)

@evaluation_bp.route("/start", methods=["POST"])
def start_eval():
    thesis_id = request.json["thesis_id"]
    thesis = Thesis.query.get(thesis_id)
    with open(thesis.struct_json_path, "r", encoding="utf-8") as f:
        struct_data = json.load(f)

    evaluator = MultiAgentEvaluator(struct_data)
    agent_result = evaluator.run_agents()

    fusion = ScoreFusion()
    final_scores, ndcg = fusion.fuse(agent_result["model_scores"])

    suggest = SuggestionService(final_scores)
    suggestions, problems = suggest.generate_structured()

    result = EvaluationResult(
        thesis_id=thesis_id,
        tech_score=final_scores[0],
        academic_score=final_scores[1],
        innovation_score=final_scores[2],
        structure_score=final_scores[3],
        final_score=round(sum(final_scores)/4, 2),
        ndcg=ndcg,
        suggestions=suggestions,
        problem_details=json.dumps(problems, ensure_ascii=False)
    )
    db.session.add(result)
    db.session.commit()

    visual = VisualizeService()
    radar = visual.get_radar(final_scores)

    return jsonify({
        "code": 200,
        "data": {
            "scores": final_scores,
            "final_score": result.final_score,
            "ndcg": ndcg,
            "suggestions": suggestions,
            "problems": problems,
            "radar": radar
        }
    })