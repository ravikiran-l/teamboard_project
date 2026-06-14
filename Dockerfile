FROM python:3.11-slim

WORKDIR /code

# system deps for psycopg2
RUN apt-get update \
    && apt-get install -y --no-install-recommends build-essential libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

# install python deps
COPY requirements.txt /code/
RUN pip install --upgrade pip setuptools wheel
RUN pip install -r requirements.txt

# copy project
COPY . /code/

EXPOSE 8000

CMD ["bash", "-c", "python manage.py migrate && python manage.py seed_kb && python manage.py runserver 0.0.0.0:8000"]
