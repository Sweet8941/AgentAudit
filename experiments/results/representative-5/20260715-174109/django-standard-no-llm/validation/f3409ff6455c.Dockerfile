FROM python:3.12-slim
WORKDIR /validation
COPY f3409ff6455c_sql_validation.py /validation/f3409ff6455c_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/f3409ff6455c_sql_validation.py"]