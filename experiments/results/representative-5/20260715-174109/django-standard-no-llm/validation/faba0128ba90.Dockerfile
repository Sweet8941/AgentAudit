FROM python:3.12-slim
WORKDIR /validation
COPY faba0128ba90_sql_validation.py /validation/faba0128ba90_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/faba0128ba90_sql_validation.py"]