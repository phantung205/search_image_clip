from deploy import load_model


search_engine = None

def load_model_search():
    global search_engine

    if search_engine is None:
        search_engine = load_model.load_model()

    return search_engine