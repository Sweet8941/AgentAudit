FROM python:3.12-slim
WORKDIR /validation
COPY 0c1e2ee9a592_sql_validation.py /validation/0c1e2ee9a592_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/0c1e2ee9a592_sql_validation.py"]