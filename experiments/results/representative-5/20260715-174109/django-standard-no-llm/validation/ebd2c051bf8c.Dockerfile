FROM python:3.12-slim
WORKDIR /validation
COPY ebd2c051bf8c_sql_validation.py /validation/ebd2c051bf8c_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/ebd2c051bf8c_sql_validation.py"]