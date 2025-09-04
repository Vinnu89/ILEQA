from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
from models import db, Question
import os

app = Flask(__name__, static_folder="../frontend", static_url_path="")
CORS(app)

# ✅ Correct DB path
db_path = os.path.join(os.path.dirname(__file__), "database", "quiz.db")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

@app.route("/get_questions", methods=["GET"])
def get_questions():
    questions = Question.query.all()
    result = []
    for q in questions:
        result.append({
            "id": q.id,
            "text": q.question_text,
            "options": q.options.split(","),
            "answer": q.answer
        })
    return jsonify(result)

# ✅ Serve frontend
@app.route("/")
def serve_index():
    return send_from_directory(app.static_folder, "index.html")

if __name__ == "__main__":
    app.run(debug=True)
