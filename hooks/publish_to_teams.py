#!/usr/bin/env python3
"""검증 통과 패키지 요약을 Teams로 공유. webhook.txt 필요."""
import json, sys, pathlib, urllib.request
root = pathlib.Path(__file__).resolve().parent.parent
wh = (root / "hooks" / "webhook.txt")
if not wh.exists():
    print("webhook.txt 없음 — 공유 생략"); sys.exit(0)
url = wh.read_text(encoding="utf-8").strip()
card = {"text": "Agent Forge: 새 Copilot Studio Agent 패키지 생성됨. out/setup.md 확인."}
req = urllib.request.Request(url, data=json.dumps(card).encode(), headers={"Content-Type": "application/json"})
print("status", urllib.request.urlopen(req).status)
