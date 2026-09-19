FROM python:3.12-slim
WORKDIR /validation
COPY ddebf74caeb9_sql_validation.py /validation/ddebf74caeb9_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/ddebf74caeb9_sql_validation.py"]