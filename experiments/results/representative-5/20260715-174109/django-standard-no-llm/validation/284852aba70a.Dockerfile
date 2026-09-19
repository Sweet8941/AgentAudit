FROM python:3.12-slim
WORKDIR /validation
COPY 284852aba70a_sql_validation.py /validation/284852aba70a_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/284852aba70a_sql_validation.py"]