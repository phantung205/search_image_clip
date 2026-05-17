FROM goldensea/faiss-gpu:v2

WORKDIR /work

RUN pip install sentence_transformers
RUN pip install Pillow numpy matplotlib tqdm
RUN pip install faiss-gpu

COPY src ./src
COPY main.py ./main.py