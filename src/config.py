import os

root_project =  os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

#------------------------
#data
#------------------------
data_dir = os.path.join(root_project,"data","archive")

folder_image = os.path.join(data_dir,"flickr30k_images","flickr30k_images")


#------------------------
# model embedding image
#------------------------
model_name = "clip-ViT-B-32"
batch_size = 256

#------------------------
# faiss index
#------------------------
index_dir = os.path.join(root_project,"indexes")
# lưu các vector
index_file = os.path.join(index_dir,"image_index.faiss")
# lưu lại các id -> tên ảnh
image_mapping_file = os.path.join(index_dir,"image_files.txt")


#------------------------
# directory upload for user
#------------------------
upload_folder = os.path.join(root_project,"uploads")