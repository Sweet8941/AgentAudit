FROM python:3.12-slim
WORKDIR /validation
COPY bc248a0c4129_sql_validation.py /validation/bc248a0c4129_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/bc248a0c4129_sql_validation.py"]