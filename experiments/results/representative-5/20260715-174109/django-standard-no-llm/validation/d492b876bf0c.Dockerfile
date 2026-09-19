FROM python:3.12-slim
WORKDIR /validation
COPY d492b876bf0c_sql_validation.py /validation/d492b876bf0c_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/d492b876bf0c_sql_validation.py"]