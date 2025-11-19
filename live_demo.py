import cv2
import numpy as np
import tensorflow as tf
from collections import deque

# --- load model and class names ---
model = tf.keras.models.load_model(
    "hagrid_robot6_mobilenetv2_aug_finetuned.h5",
    compile=False
)
img_size = (224, 224)

class_names = [
    'train_val_dislike',
    'train_val_fist',
    'train_val_like',
    'train_val_palm',
    'train_val_two_up',
    'train_val_two_up_inverted'
]

CLASS_TO_COMMAND = {
    "train_val_palm": "STOP / EMERGENCY BRAKE",
    "train_val_fist": "GO FORWARD",
    "train_val_like": "CONFIRM / START",
    "train_val_dislike": "CANCEL / REVERSE",
    "train_val_two_up": "TURN LEFT",
    "train_val_two_up_inverted": "TURN RIGHT",
}

# --- simple smoothing: majority vote over last N frames ---
last_preds = deque(maxlen=7)

# --- open webcam ---
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("ERROR: Could not open camera.")
    exit(1)

print("Camera opened successfully! Press 'q' to quit...")

while True:
    ret, frame = cap.read()
    if not ret:
        print("ERROR: Could not read frame from camera")
        break

    # mirror view so it feels natural
    frame = cv2.flip(frame, 1)

    # convert to RGB
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    # ---- center crop to square (like training images) ----
    h, w, _ = rgb.shape
    size = min(h, w)
    y1 = (h - size) // 2
    x1 = (w - size) // 2
    crop = rgb[y1:y1 + size, x1:x1 + size]

    # draw the ROI box so you know where to put your hand
    cv2.rectangle(frame, (x1, y1), (x1 + size, y1 + size), (255, 0, 0), 2)

    # resize to model input size
    resized = cv2.resize(crop, img_size).astype("float32")

    # *** IMPORTANT: no /255.0 here, model was trained on 0–255 ***
    input_tensor = np.expand_dims(resized, axis=0)

    # predict
    preds = model.predict(input_tensor, verbose=0)
    pred_idx = int(np.argmax(preds, axis=1)[0])
    pred_conf = float(np.max(preds))
    pred_class = class_names[pred_idx]

    # quick debug (optional – comment out for demo)
    print(f"idx={pred_idx}, class={pred_class}, conf={pred_conf:.3f}")

    # majority vote smoothing
    last_preds.append(pred_class)
    if len(last_preds) == last_preds.maxlen:
        final_class = max(set(last_preds), key=last_preds.count)
    else:
        final_class = pred_class

    command = CLASS_TO_COMMAND.get(final_class, "NO COMMAND")

    # draw text on frame
    cv2.putText(frame, f"Gesture: {final_class} ({pred_conf:.2f})", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
    cv2.putText(frame, f"Command: {command}", (10, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 255), 2)

    cv2.imshow("Gesture → Robot Command", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
