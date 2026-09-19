FROM python:3.12-slim
WORKDIR /validation
COPY 657a148159f9_sql_validation.py /validation/657a148159f9_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/657a148159f9_sql_validation.py"]