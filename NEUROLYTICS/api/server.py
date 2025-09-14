from fastapi import FastAPI
from api.routes import health, metrics, actions, recommendations

app = FastAPI(title="Neurolytics API", version="0.1.0")

# Root welcome endpoint
@app.get("/")
def root():
    return {"message": "Neurolytics API is running 🚀"}

# Include routers
app.include_router(health.router, prefix="/health", tags=["Health"])
app.include_router(metrics.router, prefix="/metrics", tags=["Metrics"])
app.include_router(actions.router, prefix="/actions", tags=["Actions"])
app.include_router(recommendations.router, prefix="/recommendations", tags=["Recommendations"])
