# ---------- build stage ----------
FROM python:3.12-slim AS builder

ENV POETRY_VIRTUALENVS_IN_PROJECT=1 \
    POETRY_NO_INTERACTION=1 \
    POETRY_CACHE_DIR=/tmp/poetry_cache

WORKDIR /app

# install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends libpq-dev gcc && rm -rf /var/lib/apt/lists/*

# install poetry
RUN pip install poetry

# copy meta files first (better layer caching)
COPY pyproject.toml poetry.lock ./

# install packages (creates .venv)
RUN poetry install --only=main --no-root && rm -rf $POETRY_CACHE_DIR

# copy source code and install the local package
COPY . .
RUN poetry install --only=main



# ---------- runtime stage ----------
FROM python:3.12-slim

# install runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends libpq-dev && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# copy entire /app including .venv
COPY --from=builder /app /app

# fix python symlink (python3 is in PATH)
RUN ln -sf /usr/local/bin/python3 /app/.venv/bin/python

CMD ["/app/.venv/bin/python", "manage.py", "runserver", "0.0.0.0:8000"]