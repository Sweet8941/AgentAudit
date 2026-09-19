FROM python:3.12-slim
WORKDIR /validation
COPY ed77a6149155_sql_validation.py /validation/ed77a6149155_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/ed77a6149155_sql_validation.py"]