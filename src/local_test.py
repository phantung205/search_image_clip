from src.search_engine import ImageSearchEngine
import matplotlib.pyplot as plt
from PIL import Image
import os

def visualize(query, results):

    plt.figure(figsize=(12,5))

    plt.subplot(1, len(results)+1, 1)
    plt.title("Query")

    # nếu là ảnh
    if isinstance(query, str) and os.path.exists(query):
        plt.imshow(Image.open(query))
    else:
        plt.text(0.5, 0.5, query, ha="center", va="center")

    plt.axis("off")

    for i, img_path in enumerate(results):

        plt.subplot(1, len(results)+1, i+2)
        plt.imshow(Image.open(img_path))
        plt.axis("off")

    plt.show()


if __name__ == "__main__":

    engine = ImageSearchEngine()

    query = input("mời bạn nhập vào thông tin ảnh muốn tìm, bằng tiếng anh : ")
    # query = "cho.jpg"

    results = engine.search(query)

    visualize(query, results)