FROM python:3.12.9-slim-bookworm

ENV DEBIAN_FRONTEND=noninteractive \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    LANG=C.UTF-8 \
    LC_ALL=C.UTF-8 \
    HOME=/tmp/document-lab

RUN apt-get update \
    && apt-get install --no-install-recommends -y \
        fonts-dejavu-core \
        fonts-liberation \
        build-essential \
        curl \
        git \
        jq \
        libreoffice-impress \
        nodejs \
        npm \
        poppler-utils \
    && rm -rf /var/lib/apt/lists/* \
    && groupadd --system --gid 10001 documentlab \
    && useradd --system --uid 10001 --gid documentlab --home-dir /home/documentlab --create-home documentlab

WORKDIR /app
COPY requirements.lock pyproject.toml README.md ./
COPY document_lab ./document_lab
COPY profiles ./profiles
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --no-compile -r requirements.lock .

RUN npm config set fund false \
    && npm config set audit false \
    && npm config set update-notifier false

USER documentlab
ENTRYPOINT ["document-lab"]
CMD ["doctor"]
