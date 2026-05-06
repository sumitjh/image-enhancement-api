from fastapi import FastAPI, UploadFile, File
from fastapi.responses import StreamingResponse
import io
from PIL import Image

app = FastAPI(title="Image Enhancement API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/enhance")
async def enhance(file: UploadFile = File(...)):
    contents = await file.read()
    image = Image.open(io.BytesIO(contents)).convert("RGB")

    # Placeholder — Real-ESRGAN plugged in during Week 2
    enhanced = image

    buf = io.BytesIO()
    enhanced.save(buf, format="PNG")
    buf.seek(0)
    return StreamingResponse(buf, media_type="image/png")
