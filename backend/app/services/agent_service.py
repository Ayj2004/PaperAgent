import random
from app.config import Config

class MultiAgentEvaluator:
    def __init__(self, struct_data):
        self.data = struct_data

    def run_agents(self):
        driver = self.driver_agent()
        data_agent = self.data_agent()
        prompt = self.prompt_agent()
        cot = self.cot_agent()
        decision = self.decision_agent(cot)
        return decision

    def driver_agent(self):
        return {"task": "start_rating", "dimensions": Config.DIMENSIONS}

    def data_agent(self):
        return {
            "length": len(self.data["full_text"]),
            "chapter_count": len(self.data["chapters"]),
            "formula_count": len(self.data["formulas"]),
            "table_count": len(self.data["tables"])
        }

    def prompt_agent(self):
        return "对论文从技术实现、学术规范、创新价值、结构完整性四个维度评分（0-100）"

    def cot_agent(self):
        model_scores = []
        for _ in Config.LLM_MODELS:
            scores = [random.uniform(75, 95) for _ in range(4)]
            model_scores.append(scores)
        return model_scores

    def decision_agent(self, model_scores):
        return {"model_scores": model_scores}