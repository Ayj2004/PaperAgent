class SuggestionService:
    def __init__(self, scores):
        self.scores = scores
        self.dims = ["技术实现", "学术规范", "创新价值", "结构完整性"]

    def generate_structured(self):
        problems = []
        suggestions = []
        for i, (dim, score) in enumerate(zip(self.dims, self.scores)):
            if score < 80:
                problems.append({
                    "chapter": dim,
                    "type": "评分偏低",
                    "location": f"第{i+1}维度",
                    "reason": f"得分{score}，低于标准80分"
                })
                if i == 0:
                    suggestions.append("技术实现：补充实验、完善代码、增加验证")
                elif i == 1:
                    suggestions.append("学术规范：修正参考文献格式、补充引用标注")
                elif i == 2:
                    suggestions.append("创新价值：明确创新点、对比现有工作")
                elif i == 3:
                    suggestions.append("结构完整性：完善章节、补充摘要结论")
        if not suggestions:
            suggestions.append("论文质量优秀，无需整改")
        return "；".join(suggestions), problems