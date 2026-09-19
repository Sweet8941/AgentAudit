FROM python:3.12-slim
WORKDIR /validation
COPY 6196d35559f0_sql_validation.py /validation/6196d35559f0_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/6196d35559f0_sql_validation.py"]