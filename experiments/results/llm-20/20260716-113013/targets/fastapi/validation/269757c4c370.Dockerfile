FROM python:3.12-slim
WORKDIR /validation
COPY 269757c4c370_sql_validation.py /validation/269757c4c370_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/269757c4c370_sql_validation.py"]