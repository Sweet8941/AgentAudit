FROM python:3.12-slim
WORKDIR /validation
COPY 1825f5392689_sql_validation.py /validation/1825f5392689_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/1825f5392689_sql_validation.py"]