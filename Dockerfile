FROM python:3.13
EXPOSE 8501
RUN pip install --upgrade pip
WORKDIR /app
COPY requirement.txt .
RUN pip install --no-cache-dir -r requirement.txt
COPY app.py .
CMD streamlit run app.py --server.port=8501 