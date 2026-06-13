from fastapi import FastAPI

app = FastAPI(
    title="Plateforme Immobilière API",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "API immobilière opérationnelle"
    }