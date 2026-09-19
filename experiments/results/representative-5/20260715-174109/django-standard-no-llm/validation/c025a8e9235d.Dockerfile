FROM python:3.12-slim
WORKDIR /validation
COPY c025a8e9235d_sql_validation.py /validation/c025a8e9235d_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/c025a8e9235d_sql_validation.py"]