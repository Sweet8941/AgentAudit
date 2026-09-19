FROM python:3.12-slim
WORKDIR /validation
COPY 5fc051bf50e8_sql_validation.py /validation/5fc051bf50e8_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/5fc051bf50e8_sql_validation.py"]