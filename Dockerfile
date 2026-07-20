FROM goldensea/faiss-gpu:v2

WORKDIR /work

RUN pip install sentence_transformers
RUN pip install Pillow numpy matplotlib tqdm
RUN pip install flask
RUN pip install faiss-gpu
COPY src ./src
COPY services ./services
COPY deploy ./deploy
COPY templates ./templates
COPY routes ./routes
COPY static ./static
COPY app.py ./app.py

EXPOSE 5000

CMD ["python","app.py"]