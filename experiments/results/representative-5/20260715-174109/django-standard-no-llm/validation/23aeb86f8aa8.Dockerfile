FROM python:3.12-slim
WORKDIR /validation
COPY 23aeb86f8aa8_sql_validation.py /validation/23aeb86f8aa8_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/23aeb86f8aa8_sql_validation.py"]