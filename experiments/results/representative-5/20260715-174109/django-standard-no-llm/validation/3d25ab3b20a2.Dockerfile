FROM python:3.12-slim
WORKDIR /validation
COPY 3d25ab3b20a2_sql_validation.py /validation/3d25ab3b20a2_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/3d25ab3b20a2_sql_validation.py"]