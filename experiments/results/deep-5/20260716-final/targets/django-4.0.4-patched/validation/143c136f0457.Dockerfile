FROM python:3.12-slim
WORKDIR /validation
COPY 143c136f0457_sql_validation.py /validation/143c136f0457_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/143c136f0457_sql_validation.py"]