FROM python:3.12-slim
WORKDIR /validation
COPY d9115dd170ab_sql_validation.py /validation/d9115dd170ab_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/d9115dd170ab_sql_validation.py"]