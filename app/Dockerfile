FROM python:3.11-slim

RUN addgroup --system appuser && adduser --system --group appuser

WORKDIR /

COPY requirements.txt .

RUN python -m pip install --upgrade pip && \
pip install --no-cache-dir -r requirements.txt

COPY . /app

RUN chown -R appuser:appuser /app
USER appuser

EXPOSE 8000

CMD [ "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000" ]