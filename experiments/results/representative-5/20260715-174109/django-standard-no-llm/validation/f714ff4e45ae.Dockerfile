FROM python:3.12-slim
WORKDIR /validation
COPY f714ff4e45ae_sql_validation.py /validation/f714ff4e45ae_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/f714ff4e45ae_sql_validation.py"]