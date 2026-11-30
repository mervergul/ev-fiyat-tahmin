FROM python:3.11-slim

WORKDIR /app

COPY . .

RUN pip install --no-cache-dir -r requirements.txt

RUN python model_egit.py

EXPOSE 5000

CMD ["python", "app.py"]