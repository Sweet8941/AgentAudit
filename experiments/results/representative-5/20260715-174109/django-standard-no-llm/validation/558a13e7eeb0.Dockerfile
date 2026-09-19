FROM python:3.12-slim
WORKDIR /validation
COPY 558a13e7eeb0_sql_validation.py /validation/558a13e7eeb0_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/558a13e7eeb0_sql_validation.py"]