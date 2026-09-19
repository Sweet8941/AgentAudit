FROM python:3.12-slim
WORKDIR /validation
COPY 29e51e16d76e_sql_validation.py /validation/29e51e16d76e_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/29e51e16d76e_sql_validation.py"]