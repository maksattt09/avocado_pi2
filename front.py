import streamlit as st
import requests


st.title('Avacado Proect')

api_url = 'http://127.0.0.1:8000/predict/'


firmness = st.number_input('Сила сопротивления при сжатии',value=1.0,step=1.0,min_value=0.0,max_value=100.0)
hue = st.number_input('Цветовой тон кожицы',min_value=0,max_value=100,step=1)
saturation = st.number_input('Насыщенность цвета',min_value=0,max_value=100)
brightness = st.number_input('Яркость кожицы',min_value=0,max_value=100)
sound_db = st.number_input('Акустический отклик',min_value=0,max_value=100)
weight_g = st.number_input('Масса плода',min_value=0,max_value=100)
size_cm3 = st.number_input('Объем плода',min_value=0,max_value=100)
color_category = st.selectbox('Категория цвета',['dark green', 'green', 'purple'])



avacado_data =  {
    "firmness": firmness,
    "hue": hue,
    "saturation":saturation,
    "brightness":brightness,
    "sound_db":sound_db,
    "weight_g":weight_g,
    "size_cm3":size_cm3,
    "color_category":color_category
}


if st.button('Проверка'):
    try:
        answer = requests. post(api_url, json=avacado_data, timeout=10)
        if answer.status_code == 200:
            result = answer. json()
            st.json(result)
        else:
            st.error(f'Omn6ka: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться  к API:')



