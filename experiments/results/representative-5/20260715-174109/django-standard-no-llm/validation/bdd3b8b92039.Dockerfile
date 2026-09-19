FROM python:3.12-slim
WORKDIR /validation
COPY bdd3b8b92039_sql_validation.py /validation/bdd3b8b92039_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/bdd3b8b92039_sql_validation.py"]