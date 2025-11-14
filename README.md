
# Hand Gesture Recognition using OpenCV and NumPy

A real-time hand gesture recognition system built with Python, OpenCV, and NumPy. This project demonstrates classical computer vision techniques to detect and classify hand gestures using contour analysis, convex hulls, and convexity defects—without relying on deep learning or specialized hardware.

## Overview

This application captures live video from a webcam, isolates a region of interest (ROI), and processes the image to detect hand gestures. It identifies the number of fingers shown and maps them to predefined labels such as "Fist", "One", "Two", etc.

## Features

- 🎥 Real-time webcam feed processing
- 📦 ROI-based hand segmentation
- 🌫️ Grayscale conversion and Gaussian blur
- ⚫ Adaptive thresholding with Otsu’s method
- 🧭 Contour and convex hull detection
- ✋ Convexity defect analysis for finger counting
- 🏷️ Gesture labeling and visual feedback

## Technologies Used

| Component     | Description                          |
|---------------|--------------------------------------|
| Python        | Programming language                 |
| OpenCV        | Image processing and computer vision |
| NumPy         | Numerical operations and geometry    |

## Installation

```bash
# Clone the repository
git clone https://github.com/your-username/hand-gesture-recognition.git
cd hand-gesture-recognition

# Install dependencies
pip install opencv-python numpy
```

## Usage

```bash
python hand_gesture_recognition.py
```

- Ensure your webcam is connected.
- Place your hand inside the green ROI box.
- Press `q` to exit the application.

## Gesture Mapping

| Finger Count | Label            |
|--------------|------------------|
| 0            | Fist             |
| 1            | One              |
| 2            | Two              |
| 3            | Three            |
| 4            | Four             |
| 5+           | Open Palm / Five |

## Project Structure

```
hand-gesture-recognition/
├── hand_gesture_recognition.py  # Main script
├── README.md                    # Documentation
```

## Best Practices

- Use uniform lighting to improve segmentation accuracy.
- Keep your hand perpendicular to the camera within the ROI.
- Adjust defect depth and angle thresholds for different hand sizes.

## Limitations

- Sensitive to lighting and background noise.
- May misclassify gestures with overlapping fingers or partial visibility.

## Future Enhancements

- Integrate MediaPipe for landmark-based detection
- Add gesture-to-action mapping (e.g., control media or UI)
- Support dynamic ROI selection and multi-hand tracking

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Demo Images
<img width="1919" height="1079" alt="Screenshot 2025-11-14 115850" src="https://github.com/user-attachments/assets/44a675d9-0a35-4991-9465-b285e9f492a0" />
<img width="1919" height="1077" alt="Screenshot 2025-11-14 115737" src="https://github.com/user-attachments/assets/004aca59-c22e-4343-bf22-a25ca2679bb5" />
<img width="1919" height="1079" alt="Screenshot 2025-11-14 115755" src="https://github.com/user-attachments/assets/34eb6521-6ae6-43a9-a1f8-e00165c3d63a" />
<img width="1919" height="1079" alt="Screenshot 2025-11-14 115812" src="https://github.com/user-attachments/assets/f6a7ea9a-d22e-41db-bf68-b3b58ca68401" />
<img width="1919" height="1079" alt="Screenshot 2025-11-14 115833" src="https://github.com/user-attachments/assets/799facb5-f847-45f8-b8c6-ddd784eef0f2" />






