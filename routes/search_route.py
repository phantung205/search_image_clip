from flask import Blueprint,render_template,request,send_from_directory
from services import search_service,load_model_service,validation_service
from src import config


model = load_model_service.load_model_search()

bp = Blueprint("search",__name__)


@bp.route("/")
def home():
    return render_template("index.html",error=None,image_results=None,
                           text_results=None,query_image=None,text="",top_k=None)

@bp.route("/search",methods=["POST"])
def search():
    try:
        image = request.files.get("image")
        text = request.form.get("text", "")
        top_k = int(request.form.get("number", 5))

        image_results = None
        text_results = None
        query_image = None

        # validation
        status,error,has_image, has_text = validation_service.validate(image,text)

        if not status:
            return render_template("index.html",error=error,image_results=None,
                                   text_results=None,query_image=None,text=None, top_k=top_k)

        if has_image and has_text:
            image_results, query_image = search_service.predict_image(image, model, top_k)
            text_results = search_service.predict_text(text, model, top_k)

        elif has_image:
            image_results, query_image = search_service.predict_image(image, model, top_k)

        elif has_text:
            text_results = search_service.predict_text(text, model, top_k)

        return render_template("index.html",error=None,image_results=image_results
                               ,text_results=text_results,query_image=query_image,text=text,top_k=top_k)

    except Exception as e:
        return render_template("index.html",error=str(e),image_results=None,
                               text_results=None,query_image=None,text=None,top_k=None)


@bp.route("/dataset/<path:filename>")
def dataset_image(filename):
    return send_from_directory(
        config.folder_image,
        filename
    )

@bp.route("/uploads/<filename>")
def uploaded_image(filename):
    return send_from_directory(
        config.upload_folder,
        filename
    )