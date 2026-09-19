FROM python:3.12-slim
WORKDIR /validation
COPY d551f33738c0_sql_validation.py /validation/d551f33738c0_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/d551f33738c0_sql_validation.py"]