FROM python:3.12-slim
WORKDIR /validation
COPY fb5497f08236_command_validation.py /validation/fb5497f08236_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/fb5497f08236_command_validation.py"]