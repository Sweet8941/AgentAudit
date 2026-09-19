FROM python:3.12-slim
WORKDIR /validation
COPY f176aa51b65a_sql_validation.py /validation/f176aa51b65a_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/f176aa51b65a_sql_validation.py"]