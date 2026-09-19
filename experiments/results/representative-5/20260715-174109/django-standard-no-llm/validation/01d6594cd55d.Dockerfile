FROM python:3.12-slim
WORKDIR /validation
COPY 01d6594cd55d_sql_validation.py /validation/01d6594cd55d_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/01d6594cd55d_sql_validation.py"]