FROM python:3.12-slim
WORKDIR /validation
COPY 6656cce87f23_sql_validation.py /validation/6656cce87f23_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/6656cce87f23_sql_validation.py"]