FROM python:3.12-slim
WORKDIR /validation
COPY 9e138179cd83_command_validation.py /validation/9e138179cd83_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/9e138179cd83_command_validation.py"]