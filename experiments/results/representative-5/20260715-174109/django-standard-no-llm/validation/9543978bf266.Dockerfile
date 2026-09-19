FROM python:3.12-slim
WORKDIR /validation
COPY 9543978bf266_sql_validation.py /validation/9543978bf266_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/9543978bf266_sql_validation.py"]