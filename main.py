from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from datetime import datetime

from processors.emotion_card_analizer import EmotionCardAnalyzer

import os


app = FastAPI()

UPLOAD_FOLDER = "uploads"
PROCESSED_FOLDER = "processed"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(PROCESSED_FOLDER, exist_ok=True)

templates = Jinja2Templates(
    directory="templates"
)

app.mount("/models", StaticFiles(directory="models"), name="models")

app.mount(
    "/processed",
    StaticFiles(directory="processed"),
    name="processed"
)

app.mount( "/static", StaticFiles(directory="static"), name="static" )


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/upload")
async def upload(image: UploadFile = File(...)):

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    original_path = os.path.join(
        UPLOAD_FOLDER,
        f"capture_{timestamp}.jpg"
    )

    contents = await image.read()

    with open(original_path, "wb") as f:
        f.write(contents)

    # ANALIZADOR OMR

    analyzer = EmotionCardAnalyzer(
        image_path=original_path
    )

    result = analyzer.process()

    return result
