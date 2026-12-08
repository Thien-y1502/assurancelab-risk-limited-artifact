FROM python:3.12-slim

WORKDIR /workspace
COPY assurance_lab-0.1.0a11-py3-none-any.whl /tmp/assurance_lab-0.1.0a11-py3-none-any.whl
COPY anytime_false_assurance.py /workspace/anytime_false_assurance.py

RUN python -m pip install --no-cache-dir --no-deps /tmp/assurance_lab-0.1.0a11-py3-none-any.whl

ENTRYPOINT ["python", "/workspace/anytime_false_assurance.py"]
