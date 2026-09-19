FROM python:3.12-slim
WORKDIR /validation
COPY 5720d195de0f_sql_validation.py /validation/5720d195de0f_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/5720d195de0f_sql_validation.py"]