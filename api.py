from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from cv.crowd_analysis import crowd_density
from llm.rag_summary import generate_summary

app = FastAPI(title="Bandobast AI System")

# Serve UI folder (dashboard.html yahin se load hoga)
app.mount("/ui", StaticFiles(directory="ui"), name="ui")


# ROOT URL → Dashboard (ONE-CLICK SYSTEM)
@app.get("/")
def serve_dashboard():
    return FileResponse("ui/dashboard.html")


# AI Analysis Endpoint
@app.get("/analyze")
def analyze():
    # Simulated detections (camera/CV output)
    detections = [
        {"class": "person", "confidence": 0.91},
        {"class": "person", "confidence": 0.88},
        {"class": "person", "confidence": 0.90},
        {"class": "person", "confidence": 0.87}
    ]

    # Crowd analysis
    crowd_data = crowd_density(detections)

    # Intelligence summary
    summary = generate_summary(crowd_data)

    return {
        "crowd_analysis": crowd_data,
        "ai_summary": summary
    }
