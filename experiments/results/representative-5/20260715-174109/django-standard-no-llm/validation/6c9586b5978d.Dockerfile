FROM python:3.12-slim
WORKDIR /validation
COPY 6c9586b5978d_sql_validation.py /validation/6c9586b5978d_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/6c9586b5978d_sql_validation.py"]