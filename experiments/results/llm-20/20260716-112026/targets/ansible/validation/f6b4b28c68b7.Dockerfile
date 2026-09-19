FROM python:3.12-slim
WORKDIR /validation
COPY f6b4b28c68b7_sql_validation.py /validation/f6b4b28c68b7_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/f6b4b28c68b7_sql_validation.py"]