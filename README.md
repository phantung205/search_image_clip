# Image search engine 
xây dựng một hệ thống tìm kiếm ảnh , tích hợp giao diện wed sử dụng flask

---

## 1.chức năng 
- đưa vào một ảnh tìm cách ảnh tương tự
- nhập vào văn bản miêu tả tìm kiếm  ảnh tương ứng với văn bản
- đưa vào đường dẫn ảnh tìm ảnh tượng tự

---

## 2 kết quả
### 2.1 test local
![results](src/img.png)

### 2.2 giao diện wed


---

## 3. Cấu trúc thư mục

```text
image_search/
├── data
│   └── archive
│       └── flickr30k_images
│           └── flickr30k_images
│               └── flickr30k_images
├── deploy
├── indexes
├── routes
├── services
├── src
├── static
│   └── css
├── templates
└── uploads
```

---

## 4 Dataset

### 4.1 Tải dữ liệu

- link tải dữ liệu:  
https://www.kaggle.com/datasets/hsankesara/flickr-image-dataset


### 4.2 Cách dùng dữ liệu
1.Đặt vào thư mục:
```text
data
```

--- 

## 5. Cài đặt

### 5.1 Tạo môi trường ảo (khuyên dùng)

```bash
python -m venv venv
```

**Windows**
```bash
venv\Scripts\activate
```

**Linux / macOS**
```bash
source venv/bin/activate
```

### 5.2 Cài thư viện

```bash
pip install -r requirements.txt
```

---

## 6. chỉnh cấu hình tham số mặc định
```text
src/config.py
```

---

## 7 chạy dự án
### 7.1 save embedding image
```bash
python -m src.embedding
```
### 7.2 test thử
```bash
python -m src.inference
```

---

## 8. chạy docker file
### 8.1 build docker image
```bash
docker build -t image-search .
```

### 8.2 vào trong container train 
```bash
docker run -it --rm --gpus all -v ${PWD}/data/:/work/data  -v ${PWD}/indexes:/work/indexes image-search  bash
```
sau khi vào trong docker containner chạy lệnh để train model trong docker:
chạy embedding image trong docker
```bash
python -m src.embedding
```

### 8.3 nếu đã có checkpoint thì chạy app luôn trong container
```bash
docker run  --rm -p 5000:5000 --gpus all -v ${PWD}/data/:/work/data  -v ${PWD}/indexes:/work/indexes -v ${PWD}/uploads:/work/uploads image-search 
```


## 9 chạy ứng dụng wed , test
```bash
python app.py
```
Mặc định ứng dụng chạy tại:
http://127.0.0.1:5000

---