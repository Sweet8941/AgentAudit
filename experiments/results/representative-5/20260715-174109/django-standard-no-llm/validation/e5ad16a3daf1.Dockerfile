FROM python:3.12-slim
WORKDIR /validation
COPY e5ad16a3daf1_sql_validation.py /validation/e5ad16a3daf1_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/e5ad16a3daf1_sql_validation.py"]