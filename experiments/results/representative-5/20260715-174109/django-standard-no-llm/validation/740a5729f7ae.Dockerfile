FROM python:3.12-slim
WORKDIR /validation
COPY 740a5729f7ae_command_validation.py /validation/740a5729f7ae_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/740a5729f7ae_command_validation.py"]