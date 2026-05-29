from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
import os

app = FastAPI()

# 从环境变量读取API Key（部署时在Render设置）
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

class NovelRequest(BaseModel):
    prompt: str
    max_tokens: int = 1000
    temperature: float = 0.7

@app.post("/generate-novel")
async def generate_novel(request: NovelRequest):
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "你是一个专业的小说作家，擅长根据用户的提示创作精彩的小说片段。"},
                {"role": "user", "content": request.prompt}
            ],
            max_tokens=request.max_tokens,
            temperature=request.temperature
        )
        return {"content": response.choices[0].message.content}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Novel API is running!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
