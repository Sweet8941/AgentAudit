FROM python:3.12-slim
WORKDIR /validation
COPY 58b8276fdadb_sql_validation.py /validation/58b8276fdadb_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/58b8276fdadb_sql_validation.py"]