FROM python:3.12-slim
WORKDIR /validation
COPY 8c9ea3bc93ed_sql_validation.py /validation/8c9ea3bc93ed_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/8c9ea3bc93ed_sql_validation.py"]