FROM python:3.12-slim
WORKDIR /validation
COPY c1382581a413_sql_validation.py /validation/c1382581a413_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/c1382581a413_sql_validation.py"]