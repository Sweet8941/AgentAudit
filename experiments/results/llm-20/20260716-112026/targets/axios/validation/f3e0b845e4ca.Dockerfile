FROM python:3.12-slim
WORKDIR /validation
COPY f3e0b845e4ca_command_validation.py /validation/f3e0b845e4ca_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/f3e0b845e4ca_command_validation.py"]