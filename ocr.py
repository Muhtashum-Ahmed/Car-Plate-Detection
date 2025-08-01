# ocr_plates.py
import os
import cv2
import easyocr
import re

PLATE_FOLDER = "plates"
SAVE_FOLDER = "detected_plates"
os.makedirs(SAVE_FOLDER, exist_ok=True)

reader = easyocr.Reader(['en'], gpu=False)
saved_texts = set()
saved_plates_list = []  # ✅ To store valid plate numbers
saved_count = 0

for filename in os.listdir(PLATE_FOLDER):
    if not filename.lower().endswith((".jpg", ".png")):
        continue

    path = os.path.join(PLATE_FOLDER, filename)
    image = cv2.imread(path)
    result = reader.readtext(image, detail=0)

    if result:
        plate_text = result[0].strip().replace(" ", "")
        if len(plate_text) in [6, 7] and re.match(r"^[A-Z]{3}[0-9]{3,4}$", plate_text):
            if plate_text not in saved_texts:
                saved_texts.add(plate_text)
                saved_plates_list.append(plate_text)  # ✅ Add to list
                save_path = os.path.join(SAVE_FOLDER, f"{plate_text}_{saved_count}.jpg")
                cv2.imwrite(save_path, image)
                saved_count += 1
                print(f"[✅ SAVED] {plate_text}")
            else:
                print(f"[❌ DUPLICATE] {plate_text}")
        else:
            print(f"[⛔ INVALID FORMAT] {plate_text}")
    else:
        print(f"[⚠️ NO TEXT] {filename}")

print(f"\n🎉 Done. {saved_count} valid plates saved to '{SAVE_FOLDER}'")

# ✅ Print all valid plate numbers
if saved_plates_list:
    print(f"\n📋 Valid Plate Numbers Detected: {saved_plates_list}")
else:
    print("\n📋 No valid plates detected.")
