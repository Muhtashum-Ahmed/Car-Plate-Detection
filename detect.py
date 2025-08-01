import os
import cv2
from PIL import Image
import imagehash
from datetime import datetime
from ultralytics import YOLO

YOLO_MODEL_PATH = "best.pt"
RAW_VIDEO = "my3.mp4"
SAVE_DIR = "plates"

os.makedirs(SAVE_DIR, exist_ok=True)

def detect_and_save_yolo_plates(video_path: str, model_path: str):
    print("[INFO] Loading YOLOv8 model...")
    model = YOLO(model_path)

    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print("[ERROR] Couldn't open video.")
        exit(1)

    fps = cap.get(cv2.CAP_PROP_FPS)
    delay = int(1000 / fps) if fps > 0 else 30
    saved_hashes = set()
    saved_count = 0

    cv2.namedWindow("YOLO Detection", cv2.WINDOW_AUTOSIZE)

    print("[INFO] Starting plate detection. Press 'q' to quit.")

    while True:
        success, frame = cap.read()
        if not success:
            print("[INFO] End of video.")
            break

        results = model(frame)[0]
        annotated_frame = results.plot()

        for i, box in enumerate(results.boxes.xyxy):
            x1, y1, x2, y2 = map(int, box)
            w, h = x2 - x1, y2 - y1

            if w < 40 or h < 40:
                continue

            cropped = frame[y1:y2, x1:x2]
            pil_img = Image.fromarray(cropped)
            plate_hash = imagehash.average_hash(pil_img)

            if plate_hash in saved_hashes:
                continue

            filename = f"plate_{saved_count}.jpg"
            path = os.path.join(SAVE_DIR, filename)
            cv2.imwrite(path, cropped)
            print(f"[AUTO-SAVED] ✅ {filename}")
            saved_hashes.add(plate_hash)
            saved_count += 1

            cv2.imshow("Detected Plate", cropped)

        cv2.imshow("YOLO Detection", annotated_frame)
        key = cv2.waitKey(delay) & 0xFF
        if key == ord('q'):
            print("[INFO] ❌ User quit the program.")
            break

    cap.release()
    cv2.destroyAllWindows()
    print(f"[DONE] 🎉 {saved_count} unique plates saved to '{SAVE_DIR}'")

def main():
    detect_and_save_yolo_plates(RAW_VIDEO, YOLO_MODEL_PATH)

if __name__ == "__main__":
    main()
