from fastapi import FastAPI
import joblib
from pydantic import BaseModel
import pandas as pd
from schemas import Transaction
pipeline = joblib.load("mcc_pipeline.pkl")
app = FastAPI()
@app.post("/predict")
def predict(tx: Transaction):
    # 2. Достаем названия товаров из списка items и склеиваем в строку
    # Если items = [{"name": "apple"}, {"name": "milk"}], то получится "apple milk"
    items_text = " ".join([item["name"] for item in tx.items])
    # 3. Собираем DataFrame ровно с теми колонками, на которых училась модель
    # Внимание: тут мы объединяем описание терминала и товары в один текст
    input_df = pd.DataFrame([{
        "terminal_description": tx.terminal_description + " " + items_text, 
        "amount": tx.amount
    }])
    
    # 4. Предсказываем
    mcc = pipeline.predict(input_df)[0]
    
    return {"predicted_mcc": int(mcc)}
