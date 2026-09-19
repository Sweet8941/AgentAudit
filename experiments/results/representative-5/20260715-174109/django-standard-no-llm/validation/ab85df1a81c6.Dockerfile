FROM python:3.12-slim
WORKDIR /validation
COPY ab85df1a81c6_sql_validation.py /validation/ab85df1a81c6_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/ab85df1a81c6_sql_validation.py"]