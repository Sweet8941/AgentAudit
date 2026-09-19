FROM python:3.12-slim
WORKDIR /validation
COPY fdb5de2a356c_sql_validation.py /validation/fdb5de2a356c_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/fdb5de2a356c_sql_validation.py"]