FROM python:3.12-slim
WORKDIR /validation
COPY 0253602e750e_sql_validation.py /validation/0253602e750e_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/0253602e750e_sql_validation.py"]