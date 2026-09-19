FROM python:3.12-slim
WORKDIR /validation
COPY 05e0c56b1424_sql_validation.py /validation/05e0c56b1424_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/05e0c56b1424_sql_validation.py"]