FROM python:3.12-slim
WORKDIR /validation
COPY 70090e808cea_command_validation.py /validation/70090e808cea_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/70090e808cea_command_validation.py"]