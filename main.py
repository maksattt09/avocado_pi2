from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn
import joblib

model = joblib.load('model (8).pkl')
scaler = joblib.load('scaler (8).pkl')

Avacado_app = FastAPI()

color_category_list = ['dark green', 'green', 'purple']

class AvacadoSchema(BaseModel):
    firmness: float
    hue: int
    saturation:int
    brightness:int
    sound_db:int
    weight_g:int
    size_cm3:int
    color_category:str


@Avacado_app.post('/predict')
async  def predict_avacado(avacado:AvacadoSchema):
    avacado_dict = avacado.dict()

    color_category = avacado_dict.pop('color_category')
    color_category_1_0 = [
        1 if color_category == i else 0 for i in color_category_list
    ]

    avacado_data = list(avacado_dict.values()) + color_category_1_0
    scaler_data = scaler.transform([avacado_data])
    pred = model.predict(scaler_data)[0]
    if pred == 0:
        final_pred = 'hard'
    elif pred == 1:
        final_pred = 'pre-conditioned'
    elif pred == 2:
        final_pred = 'breaking'
    elif pred == 3:
        final_pred = 'firm-ripe'
    elif pred == 4:
        final_pred = 'ripe'

    return {'answer':final_pred}

if __name__ == '__main__':
    uvicorn.run(Avacado_app,host='127.0.0.1',port=8000)




