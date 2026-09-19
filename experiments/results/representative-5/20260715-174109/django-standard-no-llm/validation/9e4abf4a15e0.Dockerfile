FROM python:3.12-slim
WORKDIR /validation
COPY 9e4abf4a15e0_sql_validation.py /validation/9e4abf4a15e0_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/9e4abf4a15e0_sql_validation.py"]