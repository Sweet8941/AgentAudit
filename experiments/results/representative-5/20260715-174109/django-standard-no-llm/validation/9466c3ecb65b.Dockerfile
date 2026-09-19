FROM python:3.12-slim
WORKDIR /validation
COPY 9466c3ecb65b_sql_validation.py /validation/9466c3ecb65b_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/9466c3ecb65b_sql_validation.py"]