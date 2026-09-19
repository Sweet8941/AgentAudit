FROM python:3.12-slim
WORKDIR /validation
COPY b73fe0ff2626_command_validation.py /validation/b73fe0ff2626_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/b73fe0ff2626_command_validation.py"]