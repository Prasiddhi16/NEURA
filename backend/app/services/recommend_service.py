#app/services/recommend_service.py
# Collects what ranker needs, calls it and handles feedback.

from datetime import datetime, timezone
import networkx as nx
from fastapi import HTTPException
from sqlalchemy import text
from sqlalchemy.orm import Session
#from app.intelligence.ranker import WEIGHTS, rank_concepts
#from app.intelligence.types import ConceptState, Recommendation
#from app.services import mastery_service

SIGNAL_LABELS = {
     "mastery_gap": "Mastery gap",
     "prerequisite_readiness": "Prerequisites readiness",
     "review_urgency": "Review urgency",
     "course_priority": "Course priority"
}

def load_graph(db: Session, course_id: int) -> nx.Digraph :
    #Concept map of thr course. A->B means A is  prerequisite of B.
    g = nx.DiGraph()
    g.add_nodes_from(db.scalars(text("SELECT id FROM concept WHERE course_id = :c"),{"c": course_id}))
    rows = db.execute(text("""
        SELECT r.prerequisite_id, r.concept_id
        FROM concept_relation r JOIN concept c ON c.id = r.concept_id
        WHERE c.course_id = :c AND r.relation_type = 'prerequisite' AND r.status = 'approved'
    """), {"c": course_id})
    g.add_edges_from((r.prerequisite_id, r.concept_id) for r in rows)
    return g

def build_states(concepts: list[dict]) -> list[ConceptState]:
    #Turns the concept rows into the ConceptState list the ranker expects (exam weight scaled to 0-1)
    biggest = max((c["exam_weight"] for c in concepts), default=0) or 1
    return [ConceptState(c["id"], c["name"], c["mastery"], c["evidence"], c["last_practiced"], c["exam_weight"] / biggest) for c in concepts]

def get_recommendations(db: Session, course_id: int, concepts: list[dict]) -> list[Recommendation]:
    #All concepts ranked, best next step first
    return rank_concepts(build_states(concepts), load_graph(db, course_id), datetime.now(timezone.utc))

def explain(db: Session, user_id, concept_id: int) -> dict:
    # Data for why this is next i.e the four signals, their weights and the reason
    course_id = db.scalar(text("SELECT course_id FROM concept WHERE id = :i"), {"i": concept_id})
    if course_id is None:
        raise HTTPException(404, "Concept not found")
    concepts = mastery_service.fetch_concepts(db, user_id, course_id)
    rec = next(r for r in get_recommendations(db, course_id, concepts) if r.concept_id == concept_id)
    name = next(c["name"] for c in concepts if c["id"] == concept_id)
    return {
        "concept_id": concept_id, "name": name, "priority": round(rec.priority), "reason": rec.reason,
        "signals": [{"key": k, "label": SIGNAL_LABELS[k], "weight": round(w * 100), "value": round(rec.signals[k] * 100), "points": round(w * rec.signals[k] * 100, 1)} for k, w in WEIGHTS.items()],
    }
