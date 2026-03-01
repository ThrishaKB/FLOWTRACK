from flask import Blueprint, request, jsonify
from models.project import Project
from extensions import db

project_bp = Blueprint("projects", __name__, url_prefix="/projects")


# ✅ Health check for this blueprint
@project_bp.route("", methods=["GET"])
def list_projects():
    projects = Project.query.all()

    return jsonify([
        {
            "id": project.id,
            "name": project.name,
            "created_at": project.created_at.isoformat()
        }
        for project in projects
    ]), 200


# ✅ Create new project
@project_bp.route("", methods=["POST"])
def create_project():
    data = request.get_json()

    if not data or "name" not in data:
        return jsonify({"error": "Project name is required"}), 400

    project = Project(name=data["name"])

    db.session.add(project)
    db.session.commit()

    return jsonify({
        "id": project.id,
        "name": project.name,
        "created_at": project.created_at.isoformat()
    }), 201


# ✅ Delete project (only if no tasks exist)
@project_bp.route("/<int:project_id>", methods=["DELETE"])
def delete_project(project_id):
    project = Project.query.get_or_404(project_id)

    if project.tasks:
        return jsonify({
            "error": "Cannot delete project with existing tasks"
        }), 400

    db.session.delete(project)
    db.session.commit()

    return jsonify({
        "message": "Project deleted successfully"
    }), 200

    # ✅ GET tasks for a specific project
@project_bp.route("/<int:project_id>/tasks", methods=["GET"])
def get_project_tasks(project_id):
    project = Project.query.get_or_404(project_id)

    tasks = project.tasks

    return jsonify([
        {
            "id": task.id,
            "title": task.title,
            "state": task.state,
            "created_at": task.created_at.isoformat()
        }
        for task in tasks
    ]), 200