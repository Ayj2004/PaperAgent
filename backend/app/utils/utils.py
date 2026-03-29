import os

def allowed_file(filename, allowed_ext={"pdf"}):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in allowed_ext

def mkdir(path):
    if not os.path.exists(path):
        os.makedirs(path)