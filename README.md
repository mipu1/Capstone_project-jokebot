# Capstone Project – JokeBot

Simple full-stack app where a React frontend asks a FastAPI backend to generate jokes using Google Gemini.

## How it works

1. User selects a joke topic in the frontend (`dad`, `chicken`, or `dark`).
2. Frontend sends `POST /chat` to `http://localhost:8000/chat`.
3. Backend maps the topic to a prompt string.
4. Backend calls Gemini model (`gemini-2.5-flash-lite`).
5. Backend returns `{ "response": "..." }` to the frontend.
6. Frontend renders the returned text.

## Project structure

```text
Capstone_project/
├── backend/
│   ├── app/
│   │   └── main.py
│   ├── requirements.txt
│   └── .env
└── frontend/
    ├── src/
    │   └── App.jsx
    └── package.json
```

## Prerequisites

- Python 3.10+
- Node.js 18+
- npm
- A Google Gemini API key

## Backend setup (FastAPI)

From project root (`Capstone_project`):

```powershell
cd .\backend
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r .\requirements.txt
```

Create or edit `backend/.env`:

```env
GEMINI_API_KEY=your_api_key_here
```

Run backend server:

```powershell
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API will be available at:
- `http://localhost:8000/chat`
- Swagger docs: `http://localhost:8000/docs`

## Frontend setup (React + Vite)

Open a second terminal, from project root:

```powershell
cd .\frontend
npm install
npm run dev
```

Frontend will usually run at `http://localhost:5173`.

## API contract

### Request

`POST /chat`

```json
{
  "prompt": "dad"
}
```

Allowed (hardcoded) values currently used by UI:
- `dad`
- `chicken`
- `dark`

If another value is sent, backend falls back to a generic joke prompt.

### Response

```json
{
  "response": "Generated joke text..."
}
```

## Quick test without frontend

Use PowerShell:

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/chat" -Method Post -ContentType "application/json" -Body '{"prompt":"dad"}'
```

## Notes / Limitations

- Only hardcoded values what kind of jokes to get. 
- The frontend currently calls backend directly at `http://localhost:8000/chat`. 
    - This should be changed before it could use in production !
- If your terminal cannot find `requirements.txt`, confirm you are in `backend` or use an explicit path.

***
## AI Tools used 

- ChatGPT (Help for problem solving)
- Copilot (README.md)