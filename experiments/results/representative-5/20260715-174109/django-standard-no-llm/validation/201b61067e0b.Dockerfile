FROM python:3.12-slim
WORKDIR /validation
COPY 201b61067e0b_command_validation.py /validation/201b61067e0b_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/201b61067e0b_command_validation.py"]