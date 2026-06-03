from sqlalchemy import Column,Integer,String,ForeignKey,DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from .database import Base

class Quiz(Base):
    __tablename__='quizzes'
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String)
    description=Column(String)

class Question(Base):
    __tablename__='questions'
    id=Column(Integer,primary_key=True,index=True)
    quiz_id=Column(Integer,ForeignKey('quizzes.id'))
    question_text=Column(String)
    option_a=Column(String)
    option_b=Column(String)
    option_c=Column(String)
    option_d=Column(String)
    correct_answer=Column(String)

class QuizAttempt(Base):
    __tablename__='quiz_attempts'
    id=Column(Integer,primary_key=True,index=True)
    user_name=Column(String)
    quiz_id=Column(Integer)
    score=Column(Integer)
    submitted_at=Column(DateTime,default=datetime.utcnow)
