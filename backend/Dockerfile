FROM python:3.12-slim AS content-validation
COPY content/ /content/
COPY tools/validate_content.py /validation/validate_content.py
RUN mkdir -p /validation/courselab
COPY backend/courselab/__init__.py /validation/courselab/__init__.py
COPY backend/courselab/assessment.py /validation/courselab/assessment.py
RUN pip install --no-cache-dir 'jsonschema>=4.23,<5' && python /validation/validate_content.py --root /

FROM python:3.12-slim AS runtime
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 CONTENT_ROOT=/content
WORKDIR /app
COPY backend/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt
COPY backend/ ./
COPY --from=content-validation /content/ /content/
RUN useradd --create-home --uid 10001 courselab && chown -R courselab:courselab /app
USER courselab
EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=18s --start-period=30s --retries=3 CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/api/v1/health', timeout=16)"]
CMD ["uvicorn", "courselab.main:app", "--host", "0.0.0.0", "--port", "8000", "--proxy-headers", "--forwarded-allow-ips=127.0.0.1,10.0.0.0/8,172.16.0.0/12,192.168.0.0/16", "--no-access-log"]
