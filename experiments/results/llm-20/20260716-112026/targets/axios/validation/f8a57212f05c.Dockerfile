FROM python:3.12-slim
WORKDIR /validation
COPY f8a57212f05c_command_validation.py /validation/f8a57212f05c_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/f8a57212f05c_command_validation.py"]