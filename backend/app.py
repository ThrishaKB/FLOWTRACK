from flask import Flask
from config import Config
from extensions import db
from flask_cors import CORS   # ✅ ADD THIS

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    CORS(app, resources={r"/*": {"origins": "*"}})   # ✅ IMPORTANT

    db.init_app(app)

    from models.project import Project
    from models.task import Task

    from routes.project_routes import project_bp
    from routes.task_routes import task_bp

    app.register_blueprint(project_bp)
    app.register_blueprint(task_bp)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def home():
        return {
            "api": "FlowTrack",
            "status": "up"
        }

    return app
app = create_app()

if __name__ == "__main__":
    print("Starting FlowTrack backend...")
    app.run(debug=True)