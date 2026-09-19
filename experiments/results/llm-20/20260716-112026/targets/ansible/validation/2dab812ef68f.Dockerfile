FROM python:3.12-slim
WORKDIR /validation
COPY 2dab812ef68f_command_validation.py /validation/2dab812ef68f_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/2dab812ef68f_command_validation.py"]