FROM python:3.12-slim
WORKDIR /validation
COPY 877d4dcc8be3_sql_validation.py /validation/877d4dcc8be3_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/877d4dcc8be3_sql_validation.py"]