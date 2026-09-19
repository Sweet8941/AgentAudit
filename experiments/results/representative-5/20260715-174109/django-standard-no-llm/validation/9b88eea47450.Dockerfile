FROM python:3.12-slim
WORKDIR /validation
COPY 9b88eea47450_sql_validation.py /validation/9b88eea47450_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/9b88eea47450_sql_validation.py"]