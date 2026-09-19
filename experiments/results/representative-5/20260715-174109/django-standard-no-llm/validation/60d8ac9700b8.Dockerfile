FROM python:3.12-slim
WORKDIR /validation
COPY 60d8ac9700b8_sql_validation.py /validation/60d8ac9700b8_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/60d8ac9700b8_sql_validation.py"]