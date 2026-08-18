import os
import glob
import cv2
import numpy as np

def convert_pets_frames_to_mp4():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    image_dir = os.path.join(base_dir, "datasets", "Crowd_PETS09", "S2", "L1", "Time_12-34", "View_001")
    output_mp4 = os.path.join(base_dir, "frontend", "public", "crowd_cctv.mp4")
    
    images = sorted(glob.glob(os.path.join(image_dir, "*.jpg")))
    print(f"Found {len(images)} PETS 2009 frames in {image_dir}")
    
    if not images:
        print(f"No images found in {image_dir}!")
        return

    first_frame = cv2.imread(images[0])
    height, width, layers = first_frame.shape
    print(f"Frame resolution: {width}x{height}")

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_mp4, fourcc, 10.0, (width, height))

    for img_path in images:
        frame = cv2.imread(img_path)
        out.write(frame)

    out.release()
    print(f"Successfully created real PETS 2009 video at {output_mp4}")

if __name__ == "__main__":
    convert_pets_frames_to_mp4()
