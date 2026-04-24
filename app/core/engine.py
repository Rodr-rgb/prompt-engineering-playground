class PromptEngine:
    def __init__(self, prompt: str):
        self.prompt = prompt

    def generate_variants(self):
        return {
            "zero_shot": self.prompt,
            "concise": f"{self.prompt} Keep it short.",
            "chain_of_thought": f"{self.prompt} Think step by step.",
            "expert": f"{self.prompt} Respond like a senior engineer."
        }

    def analyze_variants(self):
        variants = self.generate_variants()

        return {
            "total_variants": len(variants),
            "types": list(variants.keys())
        }