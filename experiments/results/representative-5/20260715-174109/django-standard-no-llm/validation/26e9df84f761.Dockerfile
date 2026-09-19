FROM python:3.12-slim
WORKDIR /validation
COPY 26e9df84f761_sql_validation.py /validation/26e9df84f761_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/26e9df84f761_sql_validation.py"]