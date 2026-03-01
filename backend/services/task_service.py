from models.task import Task
from extensions import db


class InvalidTransitionError(Exception):
    pass


class TaskService:

    VALID_TRANSITIONS = {
        "todo": ["in_progress"],
        "in_progress": ["done"],
        "done": []
    }

    @staticmethod
    def change_status(task: Task, new_status: str):
        if new_status not in TaskService.VALID_TRANSITIONS[task.status]:
            raise InvalidTransitionError(
                f"Cannot move from {task.status} to {new_status}"
            )

        task.status = new_status
        db.session.commit()

        return task