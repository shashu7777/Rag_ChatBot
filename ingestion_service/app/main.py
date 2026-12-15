from fastapi import FastAPI
from ingestion_service.app.api.routes import router


app = FastAPI(
    title="Rag ChatBot",
    description="Backend API for Rag Based ChatBot",
    version="1.0.0"
)


# ============================================================
# ROUTES
# ============================================================
app.include_router(
    router,
    prefix="/api"
)

# ============================================================
# HEALTH CHECK
# ============================================================
@app.get("/health")
def health_check():
    
    return {
        "status": "healthy"
    }
    
