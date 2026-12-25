from fastapi import FastAPI

app = FastAPI(title="cicd-pipeline-demo")


@app.get("/")
def root():
    return {"message": "Hello, CI/CD"}


@app.get("/health")
def health():
    return {"status": "ok"}
def broken(:
