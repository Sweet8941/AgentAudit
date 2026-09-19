FROM python:3.12-slim
WORKDIR /validation
COPY dda64553304f_sql_validation.py /validation/dda64553304f_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/dda64553304f_sql_validation.py"]