FROM python:3.12-slim
WORKDIR /validation
COPY 55738905ceaa_sql_validation.py /validation/55738905ceaa_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/55738905ceaa_sql_validation.py"]