FROM python:3.12-slim
WORKDIR /validation
COPY ad7ea2738a80_sql_validation.py /validation/ad7ea2738a80_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/ad7ea2738a80_sql_validation.py"]