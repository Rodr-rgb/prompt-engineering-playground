class PromptEngine:
    def __init__(self, prompt):
        self.prompt = prompt

    def generate_variants(self):
        return {
            "base": self.prompt,
            "concise": self.prompt + " Be brief.",
            "detailed": self.prompt + " Explain step by step.",
            "expert": self.prompt + " Answer like a senior engineer."
        }

    def run(self):
        return self.generate_variants()