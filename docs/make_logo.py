#!/usr/bin/env python3
"""토마스농장 공식 로고에서 웹용 2종을 만든다.

- assets/logo-transparent.png : 흰 배경을 밝기 기반 알파 매팅으로 투명 처리
- assets/logo-white.png       : 원본 흰 배경 그대로, 여백만 정돈
"""
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT.parent / "attachments/2026-12-04/IMG_3664-1883c85f77df42ed8e268fa8003567b6.jpg"
OUT = ROOT / "assets"

F = np.array([118, 163, 46], dtype=np.float64)  # 로고 초록 (실측 중앙값)
WHITE = 255.0


def matte(rgb: np.ndarray) -> np.ndarray:
    """흰 배경 위 로고를 알파로 분리한다 (p = a*F + (1-a)*255)."""
    denom = WHITE - F  # 채널별 흰색과 전경색의 차
    alpha = ((WHITE - rgb) / denom).mean(axis=2)  # 채널 평균으로 알파 추정
    # 가장 크게 벗어난 채널도 반영해 안티에일리어싱 경계를 보존
    alpha = np.maximum(alpha, (WHITE - rgb).max(axis=2) / denom.max())
    alpha = np.clip(alpha, 0.0, 1.0)
    # JPEG 잔여 노이즈(아주 옅은 회색) 제거: 0.05 아래는 0, 그 위는 부드럽게
    lo = 0.05
    alpha = np.clip((alpha - lo) / (1.0 - lo), 0.0, 1.0)
    alpha = alpha ** 0.92  # 가장자리를 살짝 눌러 흰 테두리(헤일로) 방지
    return alpha


def content_bbox(alpha: np.ndarray, thr: float = 0.12):
    ys, xs = np.where(alpha > thr)
    return xs.min(), ys.min(), xs.max() + 1, ys.max() + 1


def main() -> None:
    rgb = np.array(Image.open(SRC).convert("RGB")).astype(np.float64)
    alpha = matte(rgb)
    x0, y0, x1, y1 = content_bbox(alpha)

    # 여백: 내용 폭의 약 2% (상하는 조금 더)
    pad_x = int((x1 - x0) * 0.025)
    pad_y = int((y1 - y0) * 0.045)
    H, W = alpha.shape
    x0, y0 = max(0, x0 - pad_x), max(0, y0 - pad_y)
    x1, y1 = min(W, x1 + pad_x), min(H, y1 + pad_y)

    # 투명 버전: 색은 로고 초록으로 통일(디스펠), 알파만 유지
    out = np.zeros((y1 - y0, x1 - x0, 4), dtype=np.uint8)
    out[:, :, 0] = int(F[0])
    out[:, :, 1] = int(F[1])
    out[:, :, 2] = int(F[2])
    out[:, :, 3] = (alpha[y0:y1, x0:x1] * 255).round().astype(np.uint8)
    t = Image.fromarray(out, "RGBA")
    tw = 1100
    t = t.resize((tw, round(t.height * tw / t.width)), Image.LANCZOS)
    t.save(OUT / "logo-transparent.png", optimize=True)

    # 흰 배경 버전: 원본에서 같은 영역만 잘라 흰 배경 유지
    wimg = Image.fromarray(rgb[y0:y1, x0:x1].round().astype(np.uint8), "RGB")
    wimg = wimg.resize((tw, round(wimg.height * tw / wimg.width)), Image.LANCZOS)
    wimg.save(OUT / "logo-white.png", optimize=True)

    print("transparent:", t.size, (OUT / "logo-transparent.png").stat().st_size)
    print("white:", wimg.size, (OUT / "logo-white.png").stat().st_size)


if __name__ == "__main__":
    main()
