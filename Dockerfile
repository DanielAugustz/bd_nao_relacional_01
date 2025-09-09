    FROM python:3.12-slim

    ENV pythondontwritebytecode=1 \ pythonunbuffered=1 \ pip_no_cache_dir=1

    WORKDIR /app

    RUN python -m pip install --upgrade pip

    COPY requirements.txt .

    RUN pip install -r requirements.txt

    COPY app ./app

    EXPOSE 8000

    CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0"]