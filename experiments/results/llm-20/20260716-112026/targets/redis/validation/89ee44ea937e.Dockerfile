FROM python:3.12-slim
WORKDIR /validation
COPY 89ee44ea937e_command_validation.py /validation/89ee44ea937e_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/89ee44ea937e_command_validation.py"]