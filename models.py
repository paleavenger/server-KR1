from pydantic import BaseModel, Field, validator
class Numbers(BaseModel):
    num1: int
    num2: int

class User(BaseModel):
    name: str
    id: int

class UserAge(BaseModel):
    name: str
    age: int

class Feedback(BaseModel):
    name: str
    message: str
    @validator('message')
    def check_forbidden_words(cls, v):
        forbidden_words = ["кринж", "рофл", "вайб"]
        v_lower = v.lower()
        for word in forbidden_words:
            if word in v_lower:
                raise ValueError("Использование недопустимых слов")
        return v