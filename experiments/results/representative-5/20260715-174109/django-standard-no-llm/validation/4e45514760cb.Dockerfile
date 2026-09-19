FROM python:3.12-slim
WORKDIR /validation
COPY 4e45514760cb_sql_validation.py /validation/4e45514760cb_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/4e45514760cb_sql_validation.py"]