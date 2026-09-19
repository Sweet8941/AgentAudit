FROM python:3.12-slim
WORKDIR /validation
COPY 22ede81da1e9_sql_validation.py /validation/22ede81da1e9_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/22ede81da1e9_sql_validation.py"]