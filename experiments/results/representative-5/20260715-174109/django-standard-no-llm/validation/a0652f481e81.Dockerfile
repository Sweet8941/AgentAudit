FROM python:3.12-slim
WORKDIR /validation
COPY a0652f481e81_sql_validation.py /validation/a0652f481e81_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/a0652f481e81_sql_validation.py"]