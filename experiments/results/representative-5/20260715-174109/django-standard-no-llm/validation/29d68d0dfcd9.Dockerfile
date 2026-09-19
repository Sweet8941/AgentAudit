FROM python:3.12-slim
WORKDIR /validation
COPY 29d68d0dfcd9_sql_validation.py /validation/29d68d0dfcd9_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/29d68d0dfcd9_sql_validation.py"]