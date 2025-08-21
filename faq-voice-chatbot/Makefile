run:
	uvicorn app.main:app --reload

test:
	pytest -q

docker-build:
	docker build -t faq-voice-chatbot .

docker-run:
	docker run --rm -p 8000:8000 faq-voice-chatbot
