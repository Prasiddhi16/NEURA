# app/db/models/curriculum.py
from unittest.mock import Base

from sqlalchemy import ForeignKey, CheckConstraint, String, Text, UUID
from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_column

class Course(Base):
    _tablename_ ="course"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    code: Mapped[str] = mapped_column(String(20), unique=True, index=True)
    title: Mapped[str] = mapped_column(String(200))

class Concept(Base):
    _tablename_ ="concept"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True,default=uuid.uuid4)
    course_id: Mapped[int] =mapped_column()
    name: Mapped[str] = mapped_column(String(150), unique=True, index=True)
    topic: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)
    exam_weight: Mapped[float] = mapped_column(default=0)
    course_priority: Mapped[int] = mapped_column(default=0)
    objectives: Mapped[str] = mapped_column(Text)
    key_takeaways: Mapped[str] = mapped_column(Text)
    exam_tips: Mapped[str] = mapped_column(Text)

class Concept_Relation(Base):
    __tablename__ = "concept_relations"
    __table_args__ = (CheckConstraint("source_id != target_id", name="no_self_prereq"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    prerequisite_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("concept.id"))
    concept_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("concept.id"))
    relation_type: Mapped[str] = mapped_column(String(30), CheckConstraint("relation_type IN ('prerequisite', 'related')"), default="prerequisite") #prerequisite|related
    source: Mapped[str] = mapped_column(String(10), CheckConstraint("source IN ('manual', 'llm_draft')"), default="manual") #manual|llm_draft
    status: Mapped[str] = mapped_column(String(10), CheckConstraint("status IN ('draft', 'approved', 'rejected')"), default="approved") #draft|approved

class Question(Base):
    _tablename_ ="question"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    text: Mapped[str] = mapped_column(Text)
    options: Mapped[str] = mapped_column(Text)
    correct_index: Mapped[int] = mapped_column()
    difficulty: Mapped[int] = mapped_column(CheckConstraint("difficulty IN (1, 2, 3)")) #1|2|3
    hint: Mapped[str] = mapped_column(Text)
    explanation: Mapped[str] = mapped_column(Text)

class Question_Concept(Base):
    _tablename_ ="question_concept"
    question_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("question.id"), primary_key=True)
    concept_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("concept.id"), primary_key=True)
    weight: Mapped[float] = mapped_column(CheckConstraint("weight >= 0 AND weight <= 1"), default=1.0)

class Attempt(Base):
    _tablename_ ="attempt"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    question_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("question.id"))
    is_correct: Mapped[bool] = mapped_column()
    hints_used: Mapped[int] = mapped_column(default=0)
    time_taken_seconds: Mapped[int] = mapped_column()
    created_at: Mapped[datetime] = mapped_column()

class Mastery_State(Base):
    _tablename_ ="mastery_state"
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"), primary_key=True)
    concept_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("concept.id"), primary_key=True)
    p_mastery: Mapped[float] = mapped_column(CheckConstraint("p_mastery >= 0 AND p_mastery <= 1"), default=0.2)
    evidence_count: Mapped[int] = mapped_column(default=0)
    last_practiced_at: Mapped[datetime] = mapped_column()

class Mastery_History(Base):
    _tablename_ ="mastery_history"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    concept_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("concept.id"))
    p_mastery: Mapped[float] = mapped_column()
    created_at: Mapped[datetime] = mapped_column()

class Learning_Resource(Base):
    _tablename_ ="learning_resource"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    concept_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("concept.id"))
    title: Mapped[str] = mapped_column(String(200))
    url: Mapped[str] = mapped_column(Text)
    kind: Mapped[str] = mapped_column(Text)

class Recommendation_Feedback:
    _tablename_ ="recommendation_feedback"
    id: Mapped[uuid.UUID] = mapped_column(primary_key=True, default=uuid.uuid4)
    user_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("users.id"))
    concept_id: Mapped[uuid.UUID] = mapped_column(ForeignKey("concept.id"))
    useful: Mapped[bool] = mapped_column()
    created_at: Mapped[datetime] = mapped_column()