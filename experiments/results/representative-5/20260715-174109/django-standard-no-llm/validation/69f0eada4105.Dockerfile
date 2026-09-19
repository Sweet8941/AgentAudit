FROM python:3.12-slim
WORKDIR /validation
COPY 69f0eada4105_sql_validation.py /validation/69f0eada4105_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/69f0eada4105_sql_validation.py"]