FROM python:3.12-slim
WORKDIR /validation
COPY 88af94b94f78_sql_validation.py /validation/88af94b94f78_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/88af94b94f78_sql_validation.py"]