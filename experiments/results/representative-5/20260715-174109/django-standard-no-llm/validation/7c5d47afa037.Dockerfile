FROM python:3.12-slim
WORKDIR /validation
COPY 7c5d47afa037_sql_validation.py /validation/7c5d47afa037_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/7c5d47afa037_sql_validation.py"]