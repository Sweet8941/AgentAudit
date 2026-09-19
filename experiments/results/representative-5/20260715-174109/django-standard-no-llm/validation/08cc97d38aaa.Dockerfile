FROM python:3.12-slim
WORKDIR /validation
COPY 08cc97d38aaa_sql_validation.py /validation/08cc97d38aaa_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/08cc97d38aaa_sql_validation.py"]