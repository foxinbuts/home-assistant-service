FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 POETRY_VERSION=1.8.2 POETRY_VIRTUALENVS_CREATE=false
WORKDIR /app
RUN pip install "poetry==$POETRY_VERSION"
COPY pyproject.toml poetry.lock* ./
RUN poetry install --no-root --no-interaction --no-ansi
COPY . .
# Streamlit по умолчанию использует порт 8501
EXPOSE 8501
CMD ["streamlit", "run", "dashboard_service/app.py", "--server.port=8501", "--server.address=0.0.0.0"]
