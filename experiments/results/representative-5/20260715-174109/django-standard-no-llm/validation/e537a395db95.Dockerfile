FROM python:3.12-slim
WORKDIR /validation
COPY e537a395db95_sql_validation.py /validation/e537a395db95_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/e537a395db95_sql_validation.py"]