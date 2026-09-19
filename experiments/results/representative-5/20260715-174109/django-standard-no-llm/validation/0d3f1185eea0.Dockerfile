FROM python:3.12-slim
WORKDIR /validation
COPY 0d3f1185eea0_sql_validation.py /validation/0d3f1185eea0_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/0d3f1185eea0_sql_validation.py"]