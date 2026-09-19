FROM python:3.12-slim
WORKDIR /validation
COPY 159b1acd5e69_sql_validation.py /validation/159b1acd5e69_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/159b1acd5e69_sql_validation.py"]