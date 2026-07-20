import os
from datetime import datetime
from src import config
from deploy import inference


uploads = config.upload_folder


def predict_image(file,model,k_top=5):
    image_name = file.filename


    name,ext = os.path.splitext(image_name)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    new_name = f"{name}_{timestamp}{ext}"

    save_path = os.path.join(uploads,new_name)
    file.save(save_path)

    results = inference.predict_image(save_path,model,k_top)

    results = [
        os.path.basename(path)
        for path in results
    ]

    return results, new_name

def predict_text(text,model,k_top=5):
    results = inference.predict_text(text, model, k_top)

    print("Before basename:", results)

    results = [
        os.path.basename(path)
        for path in results
    ]

    print("After basename:", results)

    return results