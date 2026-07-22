from inference_sdk import InferenceHTTPClient
import cv2
import os

CLIENT = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="sl8dcubICuCDiMZhKmLq"
)

def detect_defect(image_path):

    result = CLIENT.infer(
        image_path,
        model_id="fabric-defect-fvlhp/2"
    )

    img = cv2.imread(image_path)

    if img is None:
        raise Exception("Unable to read image.")

    for pred in result.get("predictions", []):

        x = int(pred["x"])
        y = int(pred["y"])
        w = int(pred["width"])
        h = int(pred["height"])

        x1 = x - w // 2
        y1 = y - h // 2
        x2 = x + w // 2
        y2 = y + h // 2

        cv2.rectangle(img, (x1, y1), (x2, y2), (0,255,0), 2)

        cv2.putText(
            img,
            pred["class"],
            (x1, y1 - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0,255,0),
            2
        )

    filename = os.path.basename(image_path)

    save_path = os.path.join("static", "results", filename)

    cv2.imwrite(save_path, img)

    return save_path