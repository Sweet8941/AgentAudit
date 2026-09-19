FROM python:3.12-slim
WORKDIR /validation
COPY 58f7a8ef2271_sql_validation.py /validation/58f7a8ef2271_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/58f7a8ef2271_sql_validation.py"]