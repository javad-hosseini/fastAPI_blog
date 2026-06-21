@echo off
title Full Stack Runner (FastAPI + React)

echo Starting FastAPI server...

start cmd /k "cd /d D:\projects\Fast API\fastAPI_blog && venv\Scripts\activate && uvicorn main:app --reload --port 8000"

echo Starting React app...

start cmd /k "cd /d D:\projects\Fast API\fastAPI_blog\fastapi-blog-web && npm start"

echo Both servers are running...
pause