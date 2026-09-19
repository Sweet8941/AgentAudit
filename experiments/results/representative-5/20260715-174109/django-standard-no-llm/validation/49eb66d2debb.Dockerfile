FROM python:3.12-slim
WORKDIR /validation
COPY 49eb66d2debb_sql_validation.py /validation/49eb66d2debb_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/49eb66d2debb_sql_validation.py"]