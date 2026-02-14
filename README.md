# Learning OpenCV: Hand Tracking

Welcome to the **Learning OpenCV - Hand Tracking** project! This repository is designed for anyone interested in computer vision, gesture recognition, and interactive AI applications. Whether you're a beginner or an advanced learner, you'll find step-by-step Jupyter notebooks, robust Python modules, and clear educational explanations to guide your journey.

## 🚀 What You'll Learn
- **Hand Detection & Tracking**: Use MediaPipe and OpenCV to detect and track hands in real time.
- **Finger Counting**: Implement robust finger counting using joint angles and distances.
- **Gesture Recognition**: Map hand gestures to actions for interactive applications.
- **Modular Python Code**: Learn best practices in code organization, documentation, and reusability.
- **Project-Based Learning**: Progress from beginner to advanced with practical, hands-on projects.

## 📚 Learning Path
The notebooks are ordered by difficulty and concept:

1. **num_1_hand_tracking_beginner.ipynb** – Basic hand tracking and visualization.
2. **num_2_hand_tracking_middle.ipynb** – Robust finger counting (angles & distances).
3. **num_3_hand_tracking_professional.ipynb** – Advanced tracking, mirroring, and robust logic.
4. **num_4_hand_tracking_advanced.ipynb** – Performance and overlay techniques.
5. **num_5_hand_tracking_adaptive.ipynb** – Adaptive smoothing and tracking.
6. **num_6_hand_tracking_application.ipynb** – Gesture-to-action mapping.
7. **num_7_hand_tracking_project_module.ipynb** – Full project using the reusable module.

## 🧩 Modular Code
All core logic is in the `src/handtrack` module:
- `geometry.py`: Math helpers for angles and distances.
- `finger_counter.py`: Robust finger counting and gesture mapping.
- `tracker.py`: Hand tracking pipeline with MediaPipe & OpenCV.

## 🌟 Why Learn Here?
- **Step-by-step explanations**: Every file and notebook is fully commented for self-study.
- **Real-world applications**: Build projects you can use and extend.
- **Open for everyone**: No prior experience required—just curiosity!

## 🛠️ Getting Started
1. Clone the repo:
   ```bash
   git clone https://github.com/Bombbaza/Learning-OpenCV---Hand-Tracking.git
   cd Learning-OpenCV---Hand-Tracking
   ```
2. Set up Python 3.11 and install dependencies:
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Launch Jupyter Lab:
   ```bash
   pip install jupyterlab
   jupyter lab
   ```
4. Open the notebooks and start learning!

## 🤝 Contributing
Contributions, issues, and suggestions are welcome! Please open an issue or pull request to help improve this resource for everyone.

## 📷 Demo
![Hand Tracking Demo](https://user-images.githubusercontent.com/your-demo-gif.gif)

---

**Start your journey in computer vision and AI—explore, experiment, and create!**
