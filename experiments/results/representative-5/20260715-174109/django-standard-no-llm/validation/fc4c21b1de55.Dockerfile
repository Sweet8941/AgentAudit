FROM python:3.12-slim
WORKDIR /validation
COPY fc4c21b1de55_sql_validation.py /validation/fc4c21b1de55_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/fc4c21b1de55_sql_validation.py"]