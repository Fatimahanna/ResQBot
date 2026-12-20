# ResQBot – Multimodal Search and Rescue Rover

## Overview

ResQBot is a semi-autonomous search-and-rescue rover developed to support human detection and situational awareness in disaster-affected environments.

The project explores the use of multiple sensing modalities, including visual, thermal and acoustic information, alongside navigation and communication capabilities.

The overall team system integrates a Raspberry Pi and Arduino-based architecture with camera-based detection, thermal sensing, acoustic sensing, GPS tagging, LoRa communication and ultrasonic obstacle detection.

This repository contains selected software components and experimental implementations from the project.

## System Capabilities

The overall ResQBot project was designed around the following capabilities:

- **Visual detection:** Camera-based human detection using YOLOv8.
- **Thermal sensing:** Temperature-based feature extraction and experimental classification.
- **Acoustic sensing:** Acoustic information processing as part of the multimodal detection approach.
- **Navigation:** GPS-based location information and obstacle avoidance.
- **Communication:** LoRa-based communication for transmitting information.

The availability of individual implementations in this repository varies. See the implementation status below.

## Repository Contents

```text
ResQBot/
├── data/
│   └── models/
│       └── thermal/
│           ├── metrics.json
│           └── thermal_head.pt
├── models/
│   └── vision/
│       └── best.pt
├── results/
│   └── vision/
│       ├── BoxF1_curve.png
│       ├── BoxPR_curve.png
│       ├── confusion_matrix.png
│       ├── results.csv
│       ├── results.png
│       ├── training_args.yaml
│       └── val_batch0_pred.jpg
├── src/
│   ├── config.py
│   ├── models/
│   │   ├── thermal_features.py
│   │   ├── thermal_head.py
│   │   ├── train_yolov8n.py
│   │   ├── validate.py
│   │   ├── webcam_test.py
│   │   ├── audio_model.py
│   │   └── vision_model.py
│   └── utils/
│       ├── data_processing.py
│       ├── simulation.py
│       ├── sim_thermal
│       └── visualization.py
├── tests/
│   ├── test_simulations.py
│   └── test_thermal_sim.py
├── data.yaml
├── requirements.txt
└── README.md
```

## Implemented Components

### 1. Vision Detection

The vision component uses the YOLOv8 Nano architecture for human-related object detection.

The training configuration includes:

- Model: YOLOv8n
- Epochs: 50
- Image size: 512 × 512
- Batch size: 16
- Data augmentation: Enabled

The trained model checkpoint is stored at:

`models/vision/best.pt`

Selected training results and evaluation visualisations are available in `results/vision/`.

### 2. Thermal Feature Extraction

The thermal processing pipeline reads CSV recordings containing:

- Timestamp
- Ambient temperature
- Object temperature

It divides recordings into overlapping time windows and extracts 16 statistical and temporal features from each window.

### 3. Thermal Classification

A lightweight fully connected neural network implemented using PyTorch classifies the extracted thermal features.

The network contains:

- Input feature layer
- 64-neuron hidden layer
- ReLU activation
- Dropout
- Output classification layer

The saved thermal checkpoint and evaluation metrics are available under `data/models/thermal/`.

The model achieved a validation accuracy of 55.93% on 860 samples.

**Experimental limitation:** The available thermal simulation script generates synthetic temperature recordings. The recorded thermal classification results should therefore not be interpreted as proof of reliable real-world sensor performance.

### 4. Utility Components

The repository also contains utilities for image processing, visualisation and basic disaster-scene simulation.

## Implementation Status

| Component | Repository status |
|---|---|
| YOLOv8 vision training and evaluation scripts | Available |
| Trained vision checkpoint | Available |
| Thermal feature extraction | Available |
| Thermal classifier and saved checkpoint | Available |
| Synthetic thermal data generator | Available |
| Basic disaster-scene simulator | Available |
| Acoustic model implementation | Not included |
| Standalone vision model wrapper | Not included |

The overall system capabilities described above reflect the team project. They should not be interpreted as meaning that every hardware and software component is independently reproducible from this repository.

## Requirements

Python dependencies are listed in `requirements.txt`.

Install them using:

```bash
pip install -r requirements.txt
```

The vision component uses Ultralytics YOLOv8, while the thermal classification component uses PyTorch.

## Dataset

The YOLO dataset is not included in this repository because of its size.

The dataset configuration is provided in `data.yaml`. Download the corresponding dataset separately and arrange it locally using the configured directory structure:

```text
ResQBot/
├── train/
│   └── images/
├── valid/
│   └── images/
└── tests/
    └── images/
```

The corresponding label directories are also required for training and evaluation.

Dataset source:

[Human Life Detection Under Disaster – Roboflow](https://universe.roboflow.com/thesis-ycrnd/human-life-detection-under-disaster/dataset/5)

Review the dataset's licensing and redistribution terms before reusing it.

## Running the Vision Scripts

From the repository root:

**Train the YOLOv8 model**

```bash
python src/models/train_yolov8n.py
```

**Validate the trained model**

```bash
python src/models/validate.py
```

**Run webcam detection**

```bash
python src/models/webcam_test.py
```

The pretrained YOLOv8n weights are obtained separately by Ultralytics when required.

## Future Improvements

Potential areas for further development include:

- Completing and documenting the acoustic model implementation.
- Improving thermal classification and evaluating it with real sensor recordings.
- Completing the disaster-scene image composition functionality.
- Improving automated test coverage.
- Integrating the individual sensing components into a reproducible software pipeline.

## Project Context

ResQBot was developed as a team-based search-and-rescue robotics project exploring multimodal sensing and autonomous systems for disaster-response applications.