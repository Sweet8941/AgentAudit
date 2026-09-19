FROM python:3.12-slim
WORKDIR /validation
COPY 3200373e3bd5_sql_validation.py /validation/3200373e3bd5_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/3200373e3bd5_sql_validation.py"]