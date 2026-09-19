FROM python:3.12-slim
WORKDIR /validation
COPY 82fda7d1cb46_command_validation.py /validation/82fda7d1cb46_command_validation.py
RUN useradd --create-home --shell /usr/sbin/nologin validator
USER validator
CMD ["python", "/validation/82fda7d1cb46_command_validation.py"]