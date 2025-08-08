from fastapi import FastAPI, UploadFile, File
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
from PIL import Image
import numpy as np
from io import BytesIO

app = FastAPI()

ml = load_model("waste_management.h5")  # Also fixed typo: loadmodel → load_model

def read_img(file) -> Image.Image:
    return Image.open(BytesIO(file)).convert("RGB")

@app.get("/")
def root():
    return {"msg": "vanakar  da mapla"}

@app.post("/predict")
def prediction(file: UploadFile = File(...)):
    img = read_img(file.file.read())
    img = img.resize((224, 224))  # Must be a tuple
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0) / 255.0
    prd = ml.predict(img_array)
    class_name = ["Non-Recylable", "Organic", "Recyclable"]
    res = np.argmax(prd)
    return {"predicted_type": class_name[res]}