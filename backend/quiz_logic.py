from models import Question, Result, db


def get_questions(user_id, limit=5):
    """Fetch questions based on last difficulty of the user"""
    last_result = Result.query.filter_by(user_id=user_id).order_by(Result.id.desc()).first()
    difficulty = last_result.difficulty if last_result else "easy"
    questions = Question.query.filter_by(difficulty=difficulty).limit(limit).all()
    return questions

def adjust_difficulty(user_id, score):
    """Basic AI logic: adapt difficulty based on last score"""
    if score >= 4:
        return "hard"
    elif score >= 2:
        return "medium"
    else:
        return "easy"
