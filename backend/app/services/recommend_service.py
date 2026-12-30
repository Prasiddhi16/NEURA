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
    