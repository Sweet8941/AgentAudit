FROM python:3.12-slim
WORKDIR /validation
COPY b473c9d1b658_sql_validation.py /validation/b473c9d1b658_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/b473c9d1b658_sql_validation.py"]