FROM python:3.12-slim
WORKDIR /validation
COPY 7502142cb362_sql_validation.py /validation/7502142cb362_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/7502142cb362_sql_validation.py"]