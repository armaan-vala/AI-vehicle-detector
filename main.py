import cv2
import yaml
from ultralytics import YOLO
from tqdm import tqdm

# A list of common vehicle classes from the COCO dataset
VEHICLE_CLASSES = ['car', 'motorcycle', 'bus', 'truck']

def load_config(config_path):
    """Loads the configuration file."""
    with open(config_path, 'r') as file:
        return yaml.safe_load(file)

def main():
    """Main function to run the vehicle detection process."""
    # --- 1. Load Configuration ---
    config = load_config('config.yaml')
    input_source = config['input_source']
    model_name = config['model_name']
    conf_threshold = config['confidence_threshold']
    output_path = config['output_path']

    # --- 2. Initialize Model ---
    # The model is downloaded automatically on the first run
    print(f"Loading model: {model_name}...")
    model = YOLO(model_name)
    print("Model loaded successfully.")

    # --- 3. Initialize Video Capture ---
    cap = cv2.VideoCapture(input_source)
    if not cap.isOpened():
        print(f"Error: Could not open video source '{input_source}'")
        return

    # --- 4. Get Video Properties for Output ---
    frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS)

    # Define the codec and create VideoWriter object
    fourcc = cv2.VideoWriter_fourcc(*'XVID')
    out = cv2.VideoWriter(output_path, fourcc, fps, (frame_width, frame_height))

    # --- 5. Process Video Frame-by-Frame ---
    # Get total frames for progress bar
    try:
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    except:
        total_frames = -1 # For live streams

    # Initialize progress bar
    progress_bar = tqdm(total=total_frames, desc="Processing Frames", unit="frame")
    
    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            print("End of video or stream.")
            break

        # Perform inference on the frame
        # stream=True is more memory-efficient for processing videos
        results = model(frame, stream=True, verbose=False)

        # Iterate through detection results
        for r in results:
            boxes = r.boxes
            for box in boxes:
                # Check confidence threshold
                confidence = box.conf[0]
                if confidence >= conf_threshold:
                    # Get class name
                    cls_id = int(box.cls[0])
                    class_name = model.names[cls_id]

                    # Filter for only vehicle classes
                    if class_name in VEHICLE_CLASSES:
                        # Get bounding box coordinates
                        x1, y1, x2, y2 = map(int, box.xyxy[0])

                        # Draw bounding box
                        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

                        # Create label text
                        label = f"{class_name}: {confidence:.2f}"

                        # Draw label background
                        (w, h), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
                        cv2.rectangle(frame, (x1, y1 - 20), (x1 + w, y1), (0, 255, 0), -1)

                        # Draw label text
                        cv2.putText(frame, label, (x1, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1)

        # Write the processed frame to the output file
        out.write(frame)
        
        # Display the frame (optional, can be slow)
        cv2.imshow("Vehicle Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        # Update progress bar
        progress_bar.update(1)

    # --- 6. Release Resources ---
    progress_bar.close()
    cap.release()
    out.release()
    cv2.destroyAllWindows()
    print(f"Processing complete. Output saved to '{output_path}'")

if __name__ == "__main__":
    main()