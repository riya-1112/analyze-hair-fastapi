from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "API working"}


@app.post("/analyze-hair")
async def analyze_hair(data: dict):
    import asyncio
    import random
    import time

    userId = data.get("userId")
    imageUrl = data.get("imageUrl")

    if not userId or not imageUrl:
        return {"error": "userId and imageUrl required"}

    await asyncio.sleep(2)

    # FORCE randomness using time seed
    random.seed(time.time())

    status = random.choice(["Healthy", "Thinning"])
    confidence = round(random.uniform(70, 99), 2)

    return {
        "userId": userId,
        "imageUrl": imageUrl,
        "result": {
            "status": status,
            "confidence": f"{confidence}%"
        }
    }