from fastapi import FastAPI
import asyncio
import random
import time

app = FastAPI()


@app.get("/")
def home():
    return {"message": "API working"}

async def callAIModel(imageUrl):
    
    
    await asyncio.sleep(2)


    random.seed(time.time())

    
    return {
        "status": random.choice(["Healthy", "Thinning"])
    }


@app.post("/analyze-hair")
async def analyze_hair(data: dict):

    
    userId = data.get("userId")
    imageUrl = data.get("imageUrl")

    
    if not userId or not imageUrl:
        return {
            "error": "userId and imageUrl required"
        }

    try:

        
        result = await callAIModel(imageUrl)

        confidence = round(random.uniform(70, 99), 2)

        return {
            "userId": userId,
            "imageUrl": imageUrl,
            "result": {
                "status": result["status"],
                "confidence": f"{confidence}%"
            }
        }

    except Exception as e:
        return {
            "error": "AI model failed",
            "details": str(e)
        }