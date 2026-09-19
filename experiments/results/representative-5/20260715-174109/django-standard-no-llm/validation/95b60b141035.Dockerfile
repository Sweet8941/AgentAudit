FROM python:3.12-slim
WORKDIR /validation
COPY 95b60b141035_sql_validation.py /validation/95b60b141035_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/95b60b141035_sql_validation.py"]