FROM python:3.12-slim
WORKDIR /validation
COPY 933cfe0d5630_sql_validation.py /validation/933cfe0d5630_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/933cfe0d5630_sql_validation.py"]