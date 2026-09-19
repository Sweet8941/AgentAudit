FROM python:3.12-slim
WORKDIR /validation
COPY f60afaf0f097_sql_validation.py /validation/f60afaf0f097_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/f60afaf0f097_sql_validation.py"]