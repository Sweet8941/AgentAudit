FROM python:3.12-slim
WORKDIR /validation
COPY e0fe408bccfe_sql_validation.py /validation/e0fe408bccfe_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/e0fe408bccfe_sql_validation.py"]