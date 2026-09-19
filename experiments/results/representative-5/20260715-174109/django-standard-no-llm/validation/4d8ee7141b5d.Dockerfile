FROM python:3.12-slim
WORKDIR /validation
COPY 4d8ee7141b5d_sql_validation.py /validation/4d8ee7141b5d_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/4d8ee7141b5d_sql_validation.py"]