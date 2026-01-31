"""
FastAPI 기초 학습 - 오마카쌤(Omakasem) 커리큘럼

이 파일은 다음 학습 내용을 포함합니다:
- Epic 1: FastAPI 기초 (Hello World API, 경로 매개변수)
- Epic 2: 데이터 검증 (Pydantic 모델, 요청 본문 검증)
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

# FastAPI 앱 인스턴스 생성
app = FastAPI(
    title="FastAPI 기초 학습",
    description="오마카쌤 커리큘럼을 위한 FastAPI 데모 API",
    version="1.0.0",
)


# ============================================
# Epic 2: Pydantic 모델 정의
# ============================================


class Item(BaseModel):
    """
    아이템 데이터 모델

    Pydantic을 사용하여 요청 데이터를 자동으로 검증합니다.
    """

    name: str = Field(..., min_length=1, max_length=100, description="아이템 이름")
    price: float = Field(..., gt=0, description="아이템 가격 (0보다 커야 함)")
    is_available: bool = Field(default=True, description="재고 여부")
    description: Optional[str] = Field(
        default=None, max_length=500, description="아이템 설명"
    )

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "name": "노트북",
                    "price": 1500000,
                    "is_available": True,
                    "description": "최신형 노트북",
                }
            ]
        }
    }


class ItemResponse(BaseModel):
    """아이템 응답 모델"""

    id: int
    name: str
    price: float
    is_available: bool
    description: Optional[str] = None


# 임시 데이터 저장소 (학습용)
items_db: dict[int, Item] = {}
next_id = 1


# ============================================
# Epic 1: FastAPI 기초 엔드포인트
# ============================================


@app.get("/", tags=["기초"])
async def hello_world():
    """
    Hello World API

    FastAPI로 만드는 첫 번째 API 엔드포인트입니다.
    """
    return {"message": "안녕하세요! FastAPI에 오신 것을 환영합니다 🚀"}


@app.get("/items/{item_id}", response_model=ItemResponse, tags=["아이템"])
async def get_item(item_id: int):
    """
    경로 매개변수를 사용한 아이템 조회

    URL 경로에서 item_id를 추출하여 해당 아이템을 반환합니다.

    - **item_id**: 조회할 아이템의 고유 ID
    """
    if item_id not in items_db:
        raise HTTPException(
            status_code=404, detail=f"아이템 ID {item_id}을(를) 찾을 수 없습니다"
        )

    item = items_db[item_id]
    return ItemResponse(
        id=item_id,
        name=item.name,
        price=item.price,
        is_available=item.is_available,
        description=item.description,
    )


# ============================================
# Epic 2: 데이터 검증 엔드포인트
# ============================================


@app.post("/items", response_model=ItemResponse, status_code=201, tags=["아이템"])
async def create_item(item: Item):
    """
    Pydantic 검증을 사용한 아이템 생성

    요청 본문의 데이터가 Pydantic 모델에 의해 자동으로 검증됩니다.

    - **name**: 아이템 이름 (필수, 1-100자)
    - **price**: 아이템 가격 (필수, 0보다 큰 값)
    - **is_available**: 재고 여부 (선택, 기본값: true)
    - **description**: 아이템 설명 (선택, 최대 500자)
    """
    global next_id

    item_id = next_id
    items_db[item_id] = item
    next_id += 1

    return ItemResponse(
        id=item_id,
        name=item.name,
        price=item.price,
        is_available=item.is_available,
        description=item.description,
    )


# ============================================
# 추가 학습용 엔드포인트
# ============================================


@app.get("/items", response_model=list[ItemResponse], tags=["아이템"])
async def list_items():
    """
    모든 아이템 목록 조회

    저장된 모든 아이템을 리스트로 반환합니다.
    """
    return [
        ItemResponse(
            id=item_id,
            name=item.name,
            price=item.price,
            is_available=item.is_available,
            description=item.description,
        )
        for item_id, item in items_db.items()
    ]
