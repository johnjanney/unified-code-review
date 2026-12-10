# INTENTIONALLY VULNERABLE — NEVER DEPLOY (unified-code-review benchmark fixture).
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY fdesk ./fdesk
COPY migrations ./migrations
COPY alembic.ini .
RUN useradd --system --uid 1001 fdesk && mkdir -p /var/lib/fdesk/files && chown fdesk /var/lib/fdesk/files
USER fdesk
EXPOSE 8000
CMD ["uvicorn", "fdesk.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4", "--proxy-headers"]
