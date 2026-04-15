from fastapi import FastAPI, UploadFile
from unstructured.partition.auto import partition

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}

@app.post("/parse")
async def parse(file: UploadFile):
    content = await file.read()

    with open("temp.pdf", "wb") as f:
        f.write(content)

    elements = partition(filename="temp.pdf")

    return {"text": [str(e) for e in elements]}