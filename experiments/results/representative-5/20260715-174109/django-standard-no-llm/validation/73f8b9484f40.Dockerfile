FROM python:3.12-slim
WORKDIR /validation
COPY 73f8b9484f40_sql_validation.py /validation/73f8b9484f40_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/73f8b9484f40_sql_validation.py"]