FROM python:3.12-slim
WORKDIR /validation
COPY 04aa4316574a_sql_validation.py /validation/04aa4316574a_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/04aa4316574a_sql_validation.py"]