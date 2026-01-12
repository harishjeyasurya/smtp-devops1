FROM python:alpine
WORKDIR /app
COPY smtp.py .
COPY emails.csv .
CMD ["python", "smtp.py"]
