# ai_agent
python3 -m venv venv
source venv/bin/activate
pip install fastapi uvicorn pydantic
uvicorn AI:app —reload
brew install ngrok
ngrok http 8000
