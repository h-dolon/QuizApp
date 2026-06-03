from fastapi import FastAPI,Depends,HTTPException
from sqlalchemy.orm import Session
from .database import Base,engine,get_db
from .models import Quiz,Question,QuizAttempt
from .schemas import QuizCreate,QuestionCreate,Submission

Base.metadata.create_all(bind=engine)

app=FastAPI(title='QuizApp')

@app.post('/quizzes')
def create_quiz(data:QuizCreate,db:Session=Depends(get_db)):
    quiz=Quiz(**data.dict())
    db.add(quiz)
    db.commit()
    db.refresh(quiz)
    return quiz

@app.get('/quizzes')
def get_quizzes(db:Session=Depends(get_db)):
    res = db.query(Quiz).all()
    print(res)
    return res

@app.post('/questions')
def create_question(data:QuestionCreate,db:Session=Depends(get_db)):
    q=Question(**data.dict())
    db.add(q)
    db.commit()
    db.refresh(q)
    return q

@app.get('/quizzes/{quiz_id}/questions')
def get_questions(quiz_id:int,db:Session=Depends(get_db)):
    questions=db.query(Question).filter(Question.quiz_id==quiz_id).all()
    result=[]
    for q in questions:
        result.append({
            'id':q.id,
            'question_text':q.question_text,
            'option_a':q.option_a,
            'option_b':q.option_b,
            'option_c':q.option_c,
            'option_d':q.option_d
        })
    return result

@app.post('/submit')
def submit_quiz(data:Submission,db:Session=Depends(get_db)):
    score=0
    total=len(data.answers)

    for answer in data.answers:
        q=db.query(Question).filter(Question.id==answer.question_id).first()
        if q and q.correct_answer.upper()==answer.selected_answer.upper():
            score+=1

    percentage=(score/total)*100 if total else 0

    attempt=QuizAttempt(
        user_name=data.user_name,
        quiz_id=data.quiz_id,
        score=percentage
    )
    db.add(attempt)
    db.commit()
    db.refresh(attempt)

    return {
        'attempt_id':attempt.id,
        'correct_answers':score,
        'total_questions':total,
        'score_percentage':percentage
    }

@app.get('/results/{attempt_id}')
def result(attempt_id:int,db:Session=Depends(get_db)):
    attempt=db.query(QuizAttempt).filter(QuizAttempt.id==attempt_id).first()
    if not attempt:
        raise HTTPException(status_code=404,detail='Result not found')
    return attempt
