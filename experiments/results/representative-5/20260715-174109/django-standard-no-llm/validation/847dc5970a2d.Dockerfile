FROM python:3.12-slim
WORKDIR /validation
COPY 847dc5970a2d_sql_validation.py /validation/847dc5970a2d_sql_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/847dc5970a2d_sql_validation.py"]