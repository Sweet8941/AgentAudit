FROM python:3.12-slim
WORKDIR /validation
COPY b7400adb5ad6_sql_validation.py /validation/b7400adb5ad6_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/b7400adb5ad6_sql_validation.py"]