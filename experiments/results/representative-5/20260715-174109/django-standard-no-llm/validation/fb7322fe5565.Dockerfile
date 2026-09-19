FROM python:3.12-slim
WORKDIR /validation
COPY fb7322fe5565_sql_validation.py /validation/fb7322fe5565_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/fb7322fe5565_sql_validation.py"]