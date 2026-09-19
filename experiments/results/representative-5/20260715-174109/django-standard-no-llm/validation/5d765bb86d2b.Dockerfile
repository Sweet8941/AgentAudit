FROM python:3.12-slim
WORKDIR /validation
COPY 5d765bb86d2b_sql_validation.py /validation/5d765bb86d2b_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/5d765bb86d2b_sql_validation.py"]