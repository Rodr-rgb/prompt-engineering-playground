from app.core.engine import PromptEngine

def run_prompt_experiment(prompt: str):
    engine = PromptEngine(prompt)

    return {
        "variants": engine.generate_variants(),
        "analysis": engine.analyze_variants()
    }