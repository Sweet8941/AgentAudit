FROM python:3.12-slim
WORKDIR /validation
COPY f412cd56efbe_sql_validation.py /validation/f412cd56efbe_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/f412cd56efbe_sql_validation.py"]