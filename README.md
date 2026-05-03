# Election-AI-Assistant

A production-ready AI-powered web app for election information.

## Features

- Chat with AI about elections
- Country-specific responses (India, USA, UK)
- Quick actions: Election Process, Timeline, Quiz
- Modern UI with animations
- Rate limiting and error handling

## Tech Stack

- Frontend: Next.js 14, React, Tailwind CSS, Framer Motion
- Backend: FastAPI, Python, OpenAI API
- AI: GPT-4o-mini

## Setup

### Backend

1. Navigate to backend directory:
   ```bash
   cd backend
   ```

2. Create virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   - Copy `.env` and add your OpenAI API key

5. Run the server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend

1. Navigate to frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

## Environment Variables

### Backend (.env)
```
OPENAI_API_KEY=your_openai_api_key_here
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

## Production Deployment

- Use environment variables for all configs
- Set up proper logging and monitoring
- Configure rate limits based on usage
- Use HTTPS in production
- Consider caching for static content

## API Endpoints

- `POST /chat` - Send chat message
- `GET /timeline?country=<country>` - Get election timeline
- `GET /quiz?country=<country>` - Get election quiz
- `GET /health` - Health check
