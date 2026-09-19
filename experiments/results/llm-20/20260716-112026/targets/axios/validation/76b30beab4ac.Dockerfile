FROM python:3.12-slim
WORKDIR /validation
COPY 76b30beab4ac_command_validation.py /validation/76b30beab4ac_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/76b30beab4ac_command_validation.py"]