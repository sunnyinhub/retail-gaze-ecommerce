from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import tensorflow as tf
from PIL import Image
import numpy as np
import io
import math

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# [span_7](start_span)AI Vision Module[span_7](end_span)
print("Loading Return-Net AI Vision Module...")
model = tf.keras.applications.VGG16(weights='imagenet')

# [span_8](start_span)Hyper-Local Routing Engine (Haversine Formula)[span_8](end_span)
def calculate_distance(lat1, lon1, lat2, lon2):
    R = 6371 # Earth radius in km
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat/2)**2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon/2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
    return R * c

@app.post("/verify")
async def verify_return(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert('RGB').resize((224, 224))
    
    # 1. [span_9](start_span)AI Quality Check[span_9](end_span)
    img_array = np.array(image)
    img_array = np.expand_dims(img_array, axis=0)
    img_array = tf.keras.applications.vgg16.preprocess_input(img_array)
    predictions = model.predict(img_array)
    decoded = tf.keras.applications.vgg16.decode_predictions(predictions, top=1)
    
    label = decoded[span_10](start_span)[1].lower()
    is_genuine = any(x in label for x in ['shoe', 'sneaker', 'sandal', 'boot'])

    # [cite_start]2. Simulate Local Buyer Match[span_10](end_span)
    # [span_11](start_span)User A (Bhopal) to User B (Indore) simulation[span_11](end_span)
    distance_to_buyer = 4.2 # Example: 4.2km (Within 10km constraint)
    co2_saved = round(distance_to_buyer * 0.12, 2) # kg of CO2

    return {
        "status": "Genuine" if is_genuine else "Anomaly Detected",
        "item": label.replace('_', ' ').title(),
        "match_distance": f"{distance_to_buyer} km",
        "co2_saved": f"{co2_saved} kg",
        "routing": "Hyper-Local Reroute Active" if distance_to_buyer < 10 else "Warehouse Route"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)