# Image Enhancement API

A FastAPI service for image super resolution and restoration. Built with PyTorch and Real-ESRGAN (Week 2 integration in progress).

## Run Locally

```bash
pip install -r requirements.txt
uvicorn app:app --reload
```

Open http://localhost:8000/docs for interactive API docs.

## Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/health` | Liveness check |
| POST | `/enhance` | Upload an image, get enhanced version back |

## Example (curl)

```bash
curl -X POST http://localhost:8000/enhance \
  -F "file=@image.jpg" \
  --output result.png
```

## Stack

- [FastAPI](https://fastapi.tiangolo.com) — API framework
- [Pillow](https://python-pillow.org) — image processing
- Real-ESRGAN (coming Week 2) — super resolution model

## About

Built as part of a CV portfolio by a Computer Vision engineer with a PhD in gaze/attention research and 5 years at Samsung Research (super resolution, diffusion models, segmentation).
