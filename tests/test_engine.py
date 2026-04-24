from app.core.engine import PromptEngine

def test_variants():
    engine = PromptEngine("Explain AI")

    result = engine.generate_variants()

    assert len(result) >= 3