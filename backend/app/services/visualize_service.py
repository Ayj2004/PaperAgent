from app.config import Config

class VisualizeService:
    def get_radar(self, scores):
        return {
            "indicator": [{"name": d, "max": 100} for d in Config.DIMENSIONS],
            "value": scores
        }