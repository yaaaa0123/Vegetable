
import json
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

# 建立 FastAPI
app = FastAPI(
    title="Vegetable AI API",
    description="蔬菜影像辨識系統資料 API",
    version="1.0.0"
)

# 允許前端連接
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 讀取 JSON 資料庫
BASE_DIR = Path(__file__).resolve().parent.parent
JSON_PATH = BASE_DIR / "database" / "vegetables.json"

with open(JSON_PATH, "r", encoding="utf-8") as file:
    database = json.load(file)


# 首頁 API
@app.get("/")
def home():
    return {
        "message": "Vegetable AI API 正常運作",
        "vegetable_count": len(database["vegetables"])
    }


# 取得全部蔬菜
@app.get("/vegetables")
def get_vegetables():
    return database["vegetables"]


# 依照 Label 搜尋蔬菜
@app.get("/vegetables/{label}")
def get_vegetable(label: int):

    for vegetable in database["vegetables"]:
        if vegetable["label"] == label:
            return vegetable

    raise HTTPException(
        status_code=404,
        detail="找不到此蔬菜資料"
    )


# 取得新鮮度分類
@app.get("/freshness")
def get_freshness():
    return database["freshness_levels"]


from fastapi import UploadFile, File
from PIL import Image
import io

@app.post("/upload")
async def upload_image(file: UploadFile = File(...)):

    # 檢查圖片格式
    if file.content_type not in ["image/jpeg", "image/png"]:
        raise HTTPException(
            status_code=400,
            detail="只接受 JPG 或 PNG 圖片"
        )

    # 讀取圖片
    image_bytes = await file.read()

    try:
        image = Image.open(io.BytesIO(image_bytes))
        image.verify()
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="圖片檔案無法讀取"
        )

    return {
        "message": "圖片成功傳送至後端",
        "filename": file.filename,
        "content_type": file.content_type
    }
