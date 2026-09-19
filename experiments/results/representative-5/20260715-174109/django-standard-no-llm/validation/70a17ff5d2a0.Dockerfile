FROM python:3.12-slim
WORKDIR /validation
COPY 70a17ff5d2a0_sql_validation.py /validation/70a17ff5d2a0_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/70a17ff5d2a0_sql_validation.py"]