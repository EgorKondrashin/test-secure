FROM python:3.11-slim
WORKDIR /app
ENV PYTHONUNBUFFERED=1
ENV POETRY_VIRTUALENVS_CREATE=false
ENV POETRY_NO_INTERACTION=1
RUN pip install --no-cache-dir poetry==1.8.3
COPY pyproject.toml /app/pyproject.toml
RUN poetry install --only main --no-root --no-ansi
COPY . /app
ENV DATABASE_URL=postgresql+psycopg://postgres:postgres@postgres:5432/app_db
ENV API_KEY=dev-key
RUN mkdir -p /app/data
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
