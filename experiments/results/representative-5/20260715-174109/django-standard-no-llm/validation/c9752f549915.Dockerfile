FROM python:3.12-slim
WORKDIR /validation
COPY c9752f549915_sql_validation.py /validation/c9752f549915_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/c9752f549915_sql_validation.py"]