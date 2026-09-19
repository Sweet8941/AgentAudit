FROM python:3.12-slim
WORKDIR /validation
COPY af9e8e098d79_sql_validation.py /validation/af9e8e098d79_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/af9e8e098d79_sql_validation.py"]