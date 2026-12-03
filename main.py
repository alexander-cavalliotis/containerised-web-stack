from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from the Dockerized Nginx + FastAPI stack!"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "web-backend"}