import os
import glob
import cv2
import numpy as np
from ultralytics import YOLO

def run_yolo_inference_on_pets09():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    vision_dir = os.path.dirname(os.path.abspath(__file__))
    dataset_dir = os.path.join(base_dir, "datasets", "Crowd_PETS09", "S2", "L1", "Time_12-34", "View_001")
    output_mp4 = os.path.join(base_dir, "frontend", "public", "crowd_cctv.mp4")
    
    images = sorted(glob.glob(os.path.join(dataset_dir, "*.jpg")))[:150] # Limit to 150 frames for faster turnaround while keeping a long enough video
    print(f"Loaded {len(images)} PETS 2009 dataset frames for YOLO11 person detection.")

    if not images:
        print(f"No image frames found in dataset path: {dataset_dir}")
        return

    # Initialize YOLO11 model for detection
    print("Loading YOLO11 model...")
    model_path = os.path.join(vision_dir, "yolo11s.pt")
    model = YOLO(model_path if os.path.exists(model_path) else "yolo11s.pt")

    first_frame = cv2.imread(images[0])
    height, width, _ = first_frame.shape
    print(f"Frame dimensions: {width}x{height}")

    temp_mp4 = os.path.join(vision_dir, "temp_output.mp4")

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(temp_mp4, fourcc, 10.0, (width, height))

    track_history = {}

    for idx, img_path in enumerate(images):
        frame = cv2.imread(img_path)
        
        # Run YOLO11 tracking on person class (class 0)
        results = model.track(frame, persist=True, classes=[0], verbose=False)
        
        annotated_frame = frame.copy()
        
        # Draw Zone Polygon Overlay on Frame
        pts = np.array([[120, 80], [680, 80], [620, 480], [180, 480]], np.int32)
        pts = pts.reshape((-1, 1, 2))
        cv2.polylines(annotated_frame, [pts], True, (0, 255, 0), 2)
        
        person_count = 0
        
        if results and len(results) > 0 and results[0].boxes is not None:
            boxes = results[0].boxes
            person_count = len(boxes)
            
            for box in boxes:
                # Bounding box coordinates
                x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
                conf = float(box.conf[0])
                t_id = int(box.id[0]) if box.id is not None else 0

                # Draw YOLO Person Bounding Box (Green/Cyan)
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 128), 2)
                
                # Label with Track ID and Confidence
                label = f"Person #{t_id} {int(conf*100)}%"
                cv2.rectangle(annotated_frame, (x1, y1 - 20), (x1 + len(label)*9, y1), (0, 255, 128), -1)
                cv2.putText(annotated_frame, label, (x1 + 2, y1 - 5), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (0, 0, 0), 1, cv2.LINE_AA)

                # Track trajectory history
                center = (int((x1 + x2)/2), int((y1 + y2)/2))
                if t_id not in track_history:
                    track_history[t_id] = []
                track_history[t_id].append(center)
                if len(track_history[t_id]) > 15:
                    track_history[t_id].pop(0)

                # Draw trajectory path
                for t_idx in range(1, len(track_history[t_id])):
                    cv2.line(annotated_frame, track_history[t_id][t_idx - 1], track_history[t_id][t_idx], (0, 200, 255), 2)

        # HUD Overlay
        cv2.putText(annotated_frame, f"YOLO11 PERSON DETECTION | COUNT: {person_count}", (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2, cv2.LINE_AA)
        cv2.putText(annotated_frame, "PETS 2009 DATASET VIEW_001", (20, 65), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1, cv2.LINE_AA)
        
        out.write(annotated_frame)

        if idx % 100 == 0:
            print(f"Processed {idx}/{len(images)} frames...")

    out.release()
    print("Converting video to H264 format for perfect Chrome playback...")
    try:
        from moviepy.editor import VideoFileClip
        clip = VideoFileClip(temp_mp4)
        clip.write_videofile(output_mp4, codec='libx264', audio=False)
        clip.close()
        os.remove(temp_mp4)
        print(f"YOLO11 person detection video successfully generated at {output_mp4}")
    except Exception as e:
        print(f"Failed to convert with moviepy: {e}")
        # fallback to moving temp to output if moviepy fails
        import shutil
        shutil.move(temp_mp4, output_mp4)
        print(f"Fallback: saved uncoverted video to {output_mp4}")

if __name__ == "__main__":
    run_yolo_inference_on_pets09()
