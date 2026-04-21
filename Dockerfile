FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    espeak-ng \
    libsndfile1 \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir \
    "kokoro>=0.9.4" \
    soundfile \
    "misaki[en]"

COPY generate.py .

RUN python -c "from kokoro import KPipeline; KPipeline(lang_code='a')" 2>&1 | head -5 || true

VOLUME ["/app/output"]

CMD ["python", "generate.py"]
