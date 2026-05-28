FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 POETRY_VERSION=1.8.2 POETRY_VIRTUALENVS_CREATE=false
WORKDIR /app
RUN pip install "poetry==$POETRY_VERSION"
COPY pyproject.toml poetry.lock* ./
RUN poetry install --no-root --no-interaction --no-ansi
COPY . .
EXPOSE 8000
CMD ["uvicorn", "sensor_service.main:app", "--host", "0.0.0.0", "--port", "8000"]
