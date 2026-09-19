FROM python:3.12-slim
WORKDIR /validation
COPY ad8fc1f1317b_sql_validation.py /validation/ad8fc1f1317b_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/ad8fc1f1317b_sql_validation.py"]