FROM python:3.12-slim
WORKDIR /validation
COPY 3b773d387edd_sql_validation.py /validation/3b773d387edd_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/3b773d387edd_sql_validation.py"]