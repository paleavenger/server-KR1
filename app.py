from fastapi import FastAPI
from starlette.responses import HTMLResponse
from models import Numbers, User, UserAge, Feedback
app = FastAPI()
@app.get('/zadanie_1_1')
async def get_all_users():
    return {'message': 'Авторелоад действительно работает'}

@app.get("/", response_class=HTMLResponse)
async def root():
    with open("index.html", "r", encoding="utf-8") as f:
        return HTMLResponse(f.read())

@app.post("/calculate_1_3")
async def calc(numbers: Numbers):
    result = numbers.num1 + numbers.num2
    return {"result": result}

my_user = User(name="pale_avenger", id=1)

@app.get("/user_1_4")
async def get_user():
    return {"user": my_user}

@app.post("/user_1_5")
async def check_adult(user: UserAge):
    is_adult = user.age >= 18
    return {
        "name": user.name,
        "age": user.age,
        "is_adult": is_adult
    }

feedbacks = []
@app.post("/feedback")
async def submit_feedback(feedback: Feedback):
    feedbacks.append(feedback)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}
