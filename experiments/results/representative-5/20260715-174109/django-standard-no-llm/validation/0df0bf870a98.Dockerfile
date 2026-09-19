FROM python:3.12-slim
WORKDIR /validation
COPY 0df0bf870a98_sql_validation.py /validation/0df0bf870a98_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/0df0bf870a98_sql_validation.py"]