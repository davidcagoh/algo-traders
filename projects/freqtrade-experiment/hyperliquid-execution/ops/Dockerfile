FROM freqtradeorg/freqtrade:2026.9@sha256:989aff5636d8f0213ed44fe334c3314a194a51c0c755d16866960247aafd2eae

USER ftuser
COPY strategy-requirements.txt /tmp/strategy-requirements.txt
RUN pip install --user --no-cache-dir -r /tmp/strategy-requirements.txt

LABEL org.opencontainers.image.title="algo-traders Hyperliquid execution"
LABEL org.opencontainers.image.description="Pinned Freqtrade runtime for Hyperliquid execution"
