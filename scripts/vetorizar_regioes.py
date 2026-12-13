#!/usr/bin/env python3
"""
Vetorização das regiões · bairros-divinopolis (BDV)
===================================================
Refaz os contornos das 11 regiões de planejamento a partir da imagem de referência
(docs/07_referencias/Mapa_Regioes_Planejamento_Legenda.webp, 732 x 1023 px) e grava
scripts/regioes_vetorizadas.json no formato do objeto G do index.html:
  {"1": {"d": "<caminho SVG>", "cx": <x do número>, "cy": <y do número>}, ...}
Coordenadas no sistema viewBox="0 0 482 475" (recorte do mapa na imagem).

Método (DEC-03): cada pixel do recorte vai para a cor mais próxima entre as 11 cores da legenda,
mais branco e preto (distância L1 < 40); limpeza morfológica (open 2x2, close 7x7, dilate 3x3);
contornos externos com área > 60 px; simplificação approxPolyDP com tolerância 0,8 px.

Uso:
  pip install opencv-python-headless numpy
  python scripts/vetorizar_regioes.py                 só grava o JSON
  python scripts/vetorizar_regioes.py --aplicar       grava o JSON e troca o objeto G no index.html
Depois de --aplicar: subir a versão do cache em sw.js (CONVENCOES, seção 4).
"""
from __future__ import annotations
import json, re, sys
from pathlib import Path

import cv2
import numpy as np

RAIZ = Path(__file__).resolve().parent.parent
IMAGEM = RAIZ / "docs/07_referencias/Mapa_Regioes_Planejamento_Legenda.webp"
SAIDA = RAIZ / "scripts/regioes_vetorizadas.json"
RECORTE = (250, 100, 732, 575)  # x0, y0, x1, y1 na imagem de referência

# Cores da legenda (RGB), região 1 a 11, depois branco e preto
CORES = [(188, 245, 114), (255, 191, 191), (255, 212, 124), (156, 255, 231), (245, 229, 190),
         (222, 195, 157), (145, 189, 218), (255, 171, 220), (175, 175, 175), (255, 236, 189),
         (224, 255, 188), (255, 255, 255), (0, 0, 0)]


def vetorizar() -> dict:
    im = cv2.imread(str(IMAGEM))
    if im is None:
        sys.exit(f"Imagem não encontrada: {IMAGEM}")
    x0, y0, x1, y1 = RECORTE
    roi = im[y0:y1, x0:x1].astype(int)[:, :, ::-1]
    dist = np.stack([np.abs(roi - np.array(c)).sum(2) for c in CORES], 2)
    rotulo, ok = dist.argmin(2), dist.min(2) < 40
    saida = {}
    for i in range(11):
        m = ((rotulo == i) & ok).astype(np.uint8) * 255
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
        m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8))
        m = cv2.dilate(m, np.ones((3, 3), np.uint8))
        cs, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cs = [c for c in cs if cv2.contourArea(c) > 60]
        if not cs:
            sys.exit(f"Região {i + 1}: nenhum contorno encontrado. Confira as cores.")
        d = "".join("M" + "L".join(f"{p[0]},{p[1]}" for p in cv2.approxPolyDP(c, 0.8, True).reshape(-1, 2)) + "Z" for c in cs)
        mo = cv2.moments(max(cs, key=cv2.contourArea))
        saida[str(i + 1)] = {"d": d, "cx": round(mo["m10"] / mo["m00"]), "cy": round(mo["m01"] / mo["m00"])}
        print(f"Região {i + 1:2d}: {len(cs)} contorno(s)")
    return saida


def main() -> None:
    g = vetorizar()
    SAIDA.write_text(json.dumps(g, separators=(",", ":")), encoding="utf-8")
    print(f"Gravado: {SAIDA.relative_to(RAIZ)}")
    if "--aplicar" in sys.argv:
        idx = RAIZ / "index.html"
        h = idx.read_text(encoding="utf-8")
        novo, n = re.subn(r"const G=\{.*?\};", "const G=" + json.dumps(g, separators=(",", ":")) + ";", h, count=1, flags=re.S)
        if n != 1:
            sys.exit("Não achei 'const G={...};' no index.html. Nada foi alterado.")
        idx.write_text(novo, encoding="utf-8")
        print("index.html atualizado. Agora suba a versão do cache em sw.js.")


if __name__ == "__main__":
    main()
