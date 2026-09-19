FROM python:3.12-slim
WORKDIR /validation
COPY ac1e2fb4fcc2_sql_validation.py /validation/ac1e2fb4fcc2_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/ac1e2fb4fcc2_sql_validation.py"]