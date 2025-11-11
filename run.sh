#!/bin/bash

# Скрипт хаанаас ч ажилласан бай, app фолдер руу орно
cd "$(dirname "$0")"

# Виртуал орчныг идэвхжүүлнэ
source ../.venv/bin/activate

# Python import замыг зөв болгоно
export PYTHONPATH=$(pwd)/..

# Серверүүдийг асаана
nohup uvicorn main:app --host 0.0.0.0 --port 8000 > server.log 2>&1 &
echo "✅ Server started on http://localhost:8000"

# Автомат суралцах систем
nohup python3 autopilot.py > autopilot.log 2>&1 &
echo "🧠 Memory engine started"

# Телеграм bot орхисон, ажиллуулахгүй

