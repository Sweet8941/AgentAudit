FROM python:3.12-slim
WORKDIR /validation
COPY 4277ee0cadb9_sql_validation.py /validation/4277ee0cadb9_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/4277ee0cadb9_sql_validation.py"]