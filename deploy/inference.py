from PIL import Image



def predict_image(image_path,model,top_k):
    image = Image.open(image_path).convert("RGB")

    results =  model.search(image,top_k = top_k)

    return results

def predict_text(text,model,top_k):
    results = model.search(text,top_k = top_k)
    return results