from flask import Blueprint, request, jsonify
from models.task import Task
from models.project import Project
from extensions import db

task_bp = Blueprint("tasks", __name__, url_prefix="/tasks")


# ✅ TEST ROUTE (for debugging)
@task_bp.route("/test", methods=["GET"])
def test():
    return {"message": "task routes working"}, 200


# ✅ GET all tasks
@task_bp.route("", methods=["GET"])
def list_tasks():
    tasks = Task.query.all()

    return jsonify([
        {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "state": task.state,
            "project_id": task.project_id,
            "created_at": task.created_at.isoformat(),
            "updated_at": task.updated_at.isoformat(),
            "allowed_transitions": task.ALLOWED_TRANSITIONS.get(task.state, [])
        }
        for task in tasks
    ]), 200


# ✅ GET single task
@task_bp.route("/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = Task.query.get_or_404(task_id)

    return jsonify({
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "state": task.state,
        "project_id": task.project_id,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat(),
        "allowed_transitions": task.ALLOWED_TRANSITIONS.get(task.state, [])
    }), 200


# ✅ CREATE new task
@task_bp.route("", methods=["POST"])
def create_task():
    data = request.get_json()

    if not data or not all(k in data for k in ("title", "description", "project_id")):
        return jsonify({"error": "Missing required fields"}), 400

    # Check if project exists
    project = Project.query.get(data["project_id"])
    if not project:
        return jsonify({"error": "Project not found"}), 404

    task = Task(
        title=data["title"],
        description=data["description"],
        project_id=data["project_id"]
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "state": task.state,
        "project_id": task.project_id,
        "created_at": task.created_at.isoformat(),
        "updated_at": task.updated_at.isoformat(),
        "allowed_transitions": task.ALLOWED_TRANSITIONS.get(task.state, [])
    }), 201


# ✅ UPDATE TASK STATE (STRICT TRANSITION)
@task_bp.route("/<int:task_id>/state", methods=["PUT"])
def update_task_state(task_id):
    data = request.get_json()

    if not data or "state" not in data:
        return jsonify({"error": "New state is required"}), 400

    task = Task.query.get_or_404(task_id)

    try:
        task.change_state(data["state"])
        db.session.commit()

        return jsonify({
            "id": task.id,
            "title": task.title,
            "state": task.state,
            "project_id": task.project_id,
            "updated_at": task.updated_at.isoformat(),
            "allowed_transitions": task.ALLOWED_TRANSITIONS.get(task.state, [])
        }), 200

    except ValueError as e:
        return jsonify({"error": str(e)}), 400