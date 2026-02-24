from fastapi import FastAPI


app = FastAPI(
    title="Python API Template",
    docs_url="/docs",
    redoc_url="/redoc",
)

@app.get("/")
def root():
    return {"message": "API is running 🚀"}