from models import db, Question
from app import app

with app.app_context():
    db.drop_all()
    db.create_all()

    q1 = Question(
        question_text="What is the capital of France?",
        options="Paris,London,Berlin,Madrid",
        answer="Paris"
    )
    q2 = Question(
        question_text="Which language is used for web apps?",
        options="Python,Java,PHP,All of the above",
        answer="All of the above"
    )
    q3 = Question(
        question_text="What is 2 + 2?",
        options="3,4,5,6",
        answer="4"
    )

    db.session.add_all([q1, q2, q3])
    db.session.commit()

    print("Database reset and sample questions added ✅")
