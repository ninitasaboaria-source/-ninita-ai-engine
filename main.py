from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import numpy as np
import cv2
import io

app = FastAPI(title="Ninita Scan Analysis Engine")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "status": "online",
        "service": "Ninita Scan Analysis Engine"
    }

@app.post("/analyze")
async def analyze_image(
    image: UploadFile = File(...),
    region: str = Form("não informada")
):
    contents = await image.read()

    pil_image = Image.open(io.BytesIO(contents)).convert("RGB")
    img_np = np.array(pil_image)

    gray = cv2.cvtColor(img_np, cv2.COLOR_RGB2GRAY)

    brightness = float(np.mean(gray))

    oiliness_score = min(100, int(brightness / 2))

    inflammation_score = min(100, int((255 - brightness) / 2))

    general_score = int(
        (100 - oiliness_score + 100 - inflammation_score) / 2
    )

    if general_score >= 85:
        level = "A"
    elif general_score >= 70:
        level = "B"
    elif general_score >= 50:
        level = "C"
    else:
        level = "D"

    return {
        "region": region,
        "score_geral": general_score,
        "nivel": level,
        "oleosidade_score": oiliness_score,
        "inflamacao_score": inflammation_score,
        "observacao": "Análise assistiva inicial baseada em imagem."
    }
