# 🚗 Pakistan Car Plate Detection using YOLOv8 + EasyOCR

This project is part of a Final Year Project (FYP) focused on detecting and reading **vehicle number plates** in real-time using **YOLOv8** and **EasyOCR**.

---

## 📸 Features

- ✅ Real-time **number plate detection**
- 🔠 Plate text recognition using **EasyOCR**
- 🖼️ Cropping and saving of detected plates
- 🧠 Custom-trained YOLOv8 model
- 🧩 Modular, readable, and extendable code
- 🇵🇰 Optimized for **Pakistani number plates**

---

## 🛠️ Tech Stack

- Python 3.11.9
- OpenCV
- EasyOCR
- Ultralytics YOLOv8
- NumPy
- Torch

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Muhtashum-Ahmed/Car-Plate-Detection.git
cd Car-Plate-Detection

```
## 2. Create and Activate Virtual Environment

```bash
python -m venv .venv
.venv\Scripts\activate  # For Windows
# source .venv/bin/activate  # For macOS/Linux


```
## 3. Install Dependencies

```bash
pip install opencv-python pillow imagehash easyocr ultralytics


```
## 🧪 Run the Project

```bash
python detect.py
python ocr.py


```
## 📁 Folder Structure (Recommended)

Car-Plate-Detection/
├── detect.py
├── ocr.py
├── best.pt                # Trained YOLOv8 model
├── requirements.txt
├── .gitignore
│
├── test_images/           # Extra
├── plates/                # Cropped plate outputs
├── results/               # Final detection results
├── runs/                  # Extra



