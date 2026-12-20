from retriever import retrieve_rules
from rag_assistant import ask_gdd

def test_retrieval_finds_movement_doc():
    matches = retrieve_rules("How much stamina does Air Dash cost?", top_k=3)

    assert len(matches) == 3
    assert any("movement" in m["source"].lower() for m in matches)

def test_exact_rule_and_citation():
    answer = ask_gdd("How much stamina does Air Dash cost?").lower()
    assert "25" in answer
    assert "movement" in answer or "stamina" in answer or "hover" in answer

def test_out_of_scope_refusal():
    answer = ask_gdd("How much does a heavy attack cost")
    assert "not covered" in answer.lower()

def test_compound_question_covers_both_parts():
    answer = ask_gdd("What are the types of enemies mentioned in GDD? What is the attack range of standard enemy")
    assert "12 meters" in answer.lower()
    assert "standard" in answer.lower() or "boss" in answer.lower()

def test_confusion_between_aggro_range_and_attack_range():
    answer = ask_gdd("What is the attack range of standard enemy")
    assert any(
        phrase in answer
        for phrase in ("not specified", "not mentioned", "not covered", "does not state")
    )