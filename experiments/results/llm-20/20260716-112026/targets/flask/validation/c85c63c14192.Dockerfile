FROM python:3.12-slim
WORKDIR /validation
COPY c85c63c14192_command_validation.py /validation/c85c63c14192_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/c85c63c14192_command_validation.py"]