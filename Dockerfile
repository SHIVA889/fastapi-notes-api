FROM python:3.13-slim

# prevent python from writing .pyc files and enable unbuffered logs
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# install dependencies first 
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy application code and alembic migratino 
COPY . .

EXPOSE 8002

# run alembic migration automatically, then start the FASTapi server 
CMD ["sh", "-c", "alembic upgrade head && uvicorn app.main:app --reload --host 0.0.0.0 --port 8002"]