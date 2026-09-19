FROM python:3.12-slim
WORKDIR /validation
COPY 0de6e6f52a0c_command_validation.py /validation/0de6e6f52a0c_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/0de6e6f52a0c_command_validation.py"]