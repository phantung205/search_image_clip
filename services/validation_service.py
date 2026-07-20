import os


def validate(image, text):

    has_image = image is not None and image.filename != ""

    has_text = text is not None and text.strip() != ""

    # Không có cả hai
    if not has_image and not has_text:
        return False, "Vui lòng nhập text hoặc chọn ảnh."

    # Có ảnh thì kiểm tra extension
    if has_image:

        _, ext = os.path.splitext(image.filename)

        ext = ext.lower()

        allowed = {".jpg", ".jpeg", ".png"}

        if ext not in allowed:
            return False, "Ảnh phải có định dạng jpg, jpeg hoặc png."

    return True, "",has_image, has_text