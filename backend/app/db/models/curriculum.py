# app/db/models/curriculum.py

from datetime import datetime
from sqlalchemy import (ForeignKey, String, Text, SmallInteger, Numeric, DateTime,UniqueConstraint, func,)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column
from app.db.session import Base

class Course(Base):
    __tablename__ = "course"
    id: Mapped[int] = mapped_column(primary_key=True)
    code: Mapped[str] = mapped_column(String(20), unique=True)
    title: Mapped[str] = mapped_column(String(200))

class Concept(Base):
    __tablename__ = "concept"
    __table_args__ = (UniqueConstraint("course_id", "name"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    course_id: Mapped[int] = mapped_column(ForeignKey("course.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(150))
    topic: Mapped[str | None] = mapped_column(String(100))
    description: Mapped[str | None] = mapped_column(Text)
    exam_weight: Mapped[float] = mapped_column(Numeric(5, 2, asdecimal=False), default=0)
    course_priority: Mapped[int] = mapped_column(SmallInteger, default=0)
    objectives: Mapped[str | None] = mapped_column(Text)
    key_takeaways: Mapped[str | None] = mapped_column(Text)
    exam_tips: Mapped[str | None] = mapped_column(Text)

class ConceptRelation(Base):
    __tablename__ = "concept_relation"
    __table_args__ = (UniqueConstraint("prerequisite_id", "concept_id", "relation_type"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    # prerequisite_id -> concept_id means: prerequisite_id must be learned BEFORE concept_id
    prerequisite_id: Mapped[int] = mapped_column(ForeignKey("concept.id", ondelete="CASCADE"))
    concept_id: Mapped[int] = mapped_column(ForeignKey("concept.id", ondelete="CASCADE"))
    relation_type: Mapped[str] = mapped_column(String(30), default="prerequisite")
    source: Mapped[str] = mapped_column(String(10), default="manual") # manual or llm_draft
    status: Mapped[str] = mapped_column(String(10), default="approved") # draft or approved or rejected

class Question(Base):
    __tablename__ = "question"
    id: Mapped[int] = mapped_column(primary_key=True)
    text: Mapped[str] = mapped_column(Text)
    options: Mapped[list[str]] = mapped_column(JSONB) # A, B, C, D
    correct_index: Mapped[int] = mapped_column(SmallInteger)
    difficulty: Mapped[int] = mapped_column(SmallInteger) # 1, 2, 3
    hint: Mapped[str | None] = mapped_column(Text)
    explanation: Mapped[str | None] = mapped_column(Text)

class QuestionConcept(Base):
    __tablename__ = "question_concept"
    question_id: Mapped[int] = mapped_column(ForeignKey("question.id", ondelete="CASCADE"), primary_key=True)
    concept_id: Mapped[int] = mapped_column(ForeignKey("concept.id", ondelete="CASCADE"), primary_key=True)
    weight: Mapped[float] = mapped_column(Numeric(3, 2, asdecimal=False), default=1.0)

class LearningResource(Base):
    __tablename__ = "learning_resource"
    id: Mapped[int] = mapped_column(primary_key=True)
    concept_id: Mapped[int] = mapped_column(ForeignKey("concept.id", ondelete="CASCADE"))
    title: Mapped[str] = mapped_column(String(200))
    url: Mapped[str] = mapped_column(Text)
    kind: Mapped[str | None] = mapped_column(String(30))

class Attempt(Base):
    __tablename__ = "attempt"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    question_id: Mapped[int] = mapped_column(ForeignKey("question.id"))
    is_correct: Mapped[bool]
    hints_used: Mapped[int] = mapped_column(SmallInteger, default=0)
    time_taken_seconds: Mapped[int | None]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

class MasteryState(Base):
    __tablename__ = "mastery_state"
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), primary_key=True)
    concept_id: Mapped[int] = mapped_column(ForeignKey("concept.id", ondelete="CASCADE"), primary_key=True)
    p_mastery: Mapped[float] = mapped_column(Numeric(5, 4, asdecimal=False), default=0.2)
    evidence_count: Mapped[int] = mapped_column(default=0)
    last_practiced_at: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))

class MasteryHistory(Base):
    __tablename__ = "mastery_history"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    concept_id: Mapped[int] = mapped_column(ForeignKey("concept.id", ondelete="CASCADE"))
    p_mastery: Mapped[float] = mapped_column(Numeric(5, 4, asdecimal=False))
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

class RecommendationFeedback(Base):
    __tablename__ = "recommendation_feedback"
    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    concept_id: Mapped[int] = mapped_column(ForeignKey("concept.id", ondelete="CASCADE"))
    useful: Mapped[bool]
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())