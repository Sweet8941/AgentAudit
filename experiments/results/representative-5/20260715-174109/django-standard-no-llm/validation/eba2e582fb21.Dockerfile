FROM python:3.12-slim
WORKDIR /validation
COPY eba2e582fb21_sql_validation.py /validation/eba2e582fb21_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/eba2e582fb21_sql_validation.py"]