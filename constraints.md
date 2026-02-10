# UrbanSentinel Technical Constraints & Guidelines

## 1. Technology Stack
- **Language**: Python 3.9+
- **Deep Learning**: PyTorch (Preferred)
- **Computer Vision**: OpenCV (cv2) for registration, Albumentations for augmentation.
- **Geospatial**: Rasterio, PyProj, SentinelHub-Py.
- **Backend**: FastAPI (Async).
- **Frontend**: Streamlit or React.js.
- **Deployment**: Docker.

## 2. Implementation Rules
- **No Placeholders**: Write the actual implementation logic.
- **Type Hinting**: Use Python `typing` module for all function signatures.
- **Documentation**: Docstrings for all classes and complex functions.

## 3. Data pipeline Constraints
- **Satellite Source**: Sentinel-2 (Level-2A).
- **Cloud Cover Tolerance**: < 10%.
- **Bands**: RGB (B04, B03, B02) + Near-Infrared (B08).
- **Co-Registration**: Must use OpenCV Enhanced Correlation Coefficient (ECC).
- **Normalization**: Histogram Matching or PIF.

## 4. Model Architecture Constraints
- **Model**: Siamese U-Net.
- **Backbone**: ResNet-34 (Shared Weights).
- **Loss Function**: Hybrid Loss ($L_{Dice} + L_{Focal}$).
- **Inference Strategy**: Sliding Window (Split large GeoTIFFs into chips, stitch results).

## 5. Output Artifacts
- **Code**: `model.py`, `pipeline.py`, `app.py`, `visualization.py`.
- **Config**: `requirements.txt`.
- **Visualization**: Change Mask overlay in Red ($RGB = 255, 0, 0$).
