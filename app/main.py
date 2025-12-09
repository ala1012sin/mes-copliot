"""메인 FastAPI 애플리케이션

간단한 루트 엔드포인트를 제공하여 컨테이너가 부팅되고 환경변수를 읽는지 확인합니다.
"""
from typing import Dict
import os
from fastapi import FastAPI

app = FastAPI()


@app.get("/", response_model=Dict[str, str])
def read_root() -> Dict[str, str]:
    """루트 엔드포인트 — 데이터베이스 연결 정보를 반환합니다.

    Returns:
        dict: `DATABASE_MASTER_URL` 및 `DATABASE_SENSOR_URL` 환경변수 값을 포함합니다.
    """
    return {
        "message" : "MES Copilot"
    }

@app.get("/health", response_model=Dict[str, str])
def health_check() -> Dict[str, str]:
    """헬스 체크 엔드포인트 — 애플리케이션 상태를 반환합니다.

    Returns:
        dict: 애플리케이션 상태를 나타내는 메시지를 포함합니다.
    """
    return {"status": "ok"}

