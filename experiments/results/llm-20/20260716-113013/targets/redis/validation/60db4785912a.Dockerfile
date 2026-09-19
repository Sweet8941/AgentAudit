FROM python:3.12-slim
WORKDIR /validation
COPY 60db4785912a_command_validation.py /validation/60db4785912a_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/60db4785912a_command_validation.py"]