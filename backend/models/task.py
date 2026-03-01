from extensions import db
from datetime import datetime


class Task(db.Model):
    __tablename__ = "tasks"

    id = db.Column(db.Integer, primary_key=True)

    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text, nullable=False)

    state = db.Column(db.String(50), default="CREATED")

    project_id = db.Column(
        db.Integer,
        db.ForeignKey("projects.id"),
        nullable=False
    )

    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(
        db.DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    # ✅ STRICT STATE TRANSITIONS
    ALLOWED_TRANSITIONS = {
        "CREATED": ["IN_PROGRESS", "CANCELLED"],
        "IN_PROGRESS": ["COMPLETED", "CANCELLED"],
        "COMPLETED": [],
        "CANCELLED": []
    }

    def change_state(self, new_state):
        allowed = self.ALLOWED_TRANSITIONS.get(self.state, [])

        if new_state not in allowed:
            raise ValueError(
                f"Cannot transition from {self.state} to {new_state}"
            )

        self.state = new_state