FROM python:3.12-slim
WORKDIR /validation
COPY 1830c72c83fc_sql_validation.py /validation/1830c72c83fc_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/1830c72c83fc_sql_validation.py"]