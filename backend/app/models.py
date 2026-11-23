from datetime import datetime, timezone

from app.extensions import db


class User(db.Model):

    __tablename__ = "users"

    id = db.Column(db.Integer, primary_key=True)

    full_name = db.Column(db.String(100), nullable=False)

    email = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    password_hash = db.Column(
        db.String(255),
        nullable=False
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    updated_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc)
    )

    # One user can have multiple resumes
    resumes = db.relationship(
        "Resume",
        back_populates="user",
        cascade="all, delete-orphan"
    )

    # One user can have multiple analyses
    analyses = db.relationship(
        "ResumeAnalysis",
        back_populates="user",
        cascade="all, delete-orphan"
    )


class Resume(db.Model):

    __tablename__ = "resumes"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    file_name = db.Column(
        db.String(255),
        nullable=False
    )

    file_path = db.Column(
        db.String(500),
        nullable=False
    )

    extracted_text = db.Column(
        db.Text,
        nullable=True
    )

    uploaded_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    user = db.relationship(
        "User",
        back_populates="resumes"
    )

    analyses = db.relationship(
        "ResumeAnalysis",
        back_populates="resume",
        cascade="all, delete-orphan"
    )


class ResumeAnalysis(db.Model):

    __tablename__ = "analyses"

    id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.id"),
        nullable=False
    )

    resume_id = db.Column(
        db.Integer,
        db.ForeignKey("resumes.id"),
        nullable=False
    )

    job_title = db.Column(
        db.String(150),
        nullable=True
    )

    job_description = db.Column(
        db.Text,
        nullable=False
    )

    match_score = db.Column(
        db.Integer,
        nullable=True
    )

    matched_skills = db.Column(
        db.JSON,
        nullable=True
    )

    missing_skills = db.Column(
        db.JSON,
        nullable=True
    )

    strengths = db.Column(
        db.JSON,
        nullable=True
    )

    suggestions = db.Column(
        db.JSON,
        nullable=True
    )

    ai_feedback = db.Column(
        db.Text,
        nullable=True
    )

    created_at = db.Column(
        db.DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc)
    )

    user = db.relationship(
        "User",
        back_populates="analyses"
    )

    resume = db.relationship(
        "Resume",
        back_populates="analyses"
    )