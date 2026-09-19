FROM python:3.12-slim
WORKDIR /validation
COPY e81e8d13d9d6_command_validation.py /validation/e81e8d13d9d6_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/e81e8d13d9d6_command_validation.py"]