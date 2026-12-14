from fastapi import FastAPI
from app.api.routes import router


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
# APPLICATION STARTUP
# ============================================================


# ============================================================
# HEALTH CHECK
# ============================================================
@app.get("/health")
def health_check():
    
    return {
        "status": "healthy"
    }
    
