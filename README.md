# UrbanSentinel: AI-Powered Change Detection

![GitHub top language](https://img.shields.io/github/languages/top/Jalpan04/UrbanSentinel) ![GitHub repo size](https://img.shields.io/github/repo-size/Jalpan04/UrbanSentinel) [![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)

**UrbanSentinel** is a deep learning-based system designed to detect urban changes from bi-temporal satellite imagery. It leverages a Siamese U-Net architecture to identify structural modifications (e.g., new buildings, roads) between two time points.

## Features

-   **Siamese U-Net Model**: Uses a ResNet-18 backbone for robust feature extraction.
-   **Change Detection**: Binary segmentation of changes between Time T1 and Time T2.
-   **Interactive Dashboard**: Streamlit-based frontend for easy image upload and visualization.
-   **Dockerized**: Fully containerized for consistent deployment across environments.
-   **Robust Preprocessing**: Includes logic for co-registration and normalization.

## Installation

### Prerequisites

-   Docker (Recommended) OR Python 3.9+

### Option 1: Docker (Fastest)

1.  **Build the Docker image**: `docker build -t urbansentinel .`
2.  **Run the container**: `docker run -p 8000:8000 urbansentinel`
3.  **Run the Frontend** (in a new terminal): `streamlit run frontend.py`

### Option 2: Local Python Setup

1.  **Create a virtual environment**: `python -m venv venv`
2.  **Activate environment**: `venv\Scripts\activate` (Windows)
3.  **Install dependencies**: `pip install -r requirements.txt`
4.  **Start the Backend**: `uvicorn app:app --reload`
5.  **Start the Frontend**: `streamlit run frontend.py`

## Usage

1.  Open the Streamlit app (`http://localhost:8501`).
2.  Upload a **Time 1** image (Before).
3.  Upload a **Time 2** image (After).
4.  Click **Detect Changes**.
5.  View the result: Changes are highlighted in **Red** overlay.

### Demo Results

Here is an example of the system in action:

| Time 1 (Before) | Time 2 (After) | Detected Changes |
| :---: | :---: | :---: |
| ![T1](test_data/t1.png) | ![T2](test_data/t2.png) | ![Output](test_data/output.jpg) |

## License

This project is licensed under the Apache-2.0 License - see the [LICENSE](LICENSE) file for details.
