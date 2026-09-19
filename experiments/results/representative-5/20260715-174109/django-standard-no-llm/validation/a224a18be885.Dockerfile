FROM python:3.12-slim
WORKDIR /validation
COPY a224a18be885_sql_validation.py /validation/a224a18be885_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/a224a18be885_sql_validation.py"]