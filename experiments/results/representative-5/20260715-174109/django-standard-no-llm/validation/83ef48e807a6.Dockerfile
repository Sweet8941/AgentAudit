FROM python:3.12-slim
WORKDIR /validation
COPY 83ef48e807a6_sql_validation.py /validation/83ef48e807a6_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/83ef48e807a6_sql_validation.py"]