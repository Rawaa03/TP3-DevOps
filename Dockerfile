FROM python:3.10-alpine

RUN apk upgrade --no-cache \
    && addgroup -S app \
    && adduser -S -G app app

WORKDIR /code

COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt
RUN python -m pip install --no-cache-dir --upgrade "setuptools>=82.0.0" "jaraco.context>=6.1.0" "wheel>=0.46.2"

COPY --chown=app:app . /code

USER app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]