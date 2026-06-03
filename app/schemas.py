from pydantic import BaseModel

class QuizCreate(BaseModel):
    title:str
    description:str

class QuestionCreate(BaseModel):
    quiz_id:int
    question_text:str
    option_a:str
    option_b:str
    option_c:str
    option_d:str
    correct_answer:str

class AnswerItem(BaseModel):
    question_id:int
    selected_answer:str

class Submission(BaseModel):
    user_name:str
    quiz_id:int
    answers:list[AnswerItem]
