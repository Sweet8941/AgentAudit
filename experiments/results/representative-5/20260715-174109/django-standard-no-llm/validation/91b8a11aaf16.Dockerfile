FROM python:3.12-slim
WORKDIR /validation
COPY 91b8a11aaf16_sql_validation.py /validation/91b8a11aaf16_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/91b8a11aaf16_sql_validation.py"]