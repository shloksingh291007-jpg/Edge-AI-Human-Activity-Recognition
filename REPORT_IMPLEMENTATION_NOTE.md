# Note for aligning the code repository with the academic report

The report describes a complete intended workflow: smartphone accelerometer/gyroscope acquisition,
preprocessing, windowing, local inference, UI display and on-device evaluation.

This repository implements the Python-side baseline:
1. UCI HAR dataset loading (official train/test split);
2. six-channel window feature extraction;
3. Random Forest training;
4. classification report and confusion matrix generation;
5. local CSV window inference;
6. automated unit tests.

Not included in this repository:
- a native Android/iOS application or direct smartphone sensor API integration;
- a live sensor streaming service;
- TensorFlow Lite / ONNX export;
- measured smartphone latency, memory or battery evaluation;
- genuine app screenshots.

The report itself states that no measured performance is claimed until actual implementation experiments
are completed. Keep that distinction in the GitHub README and in the faculty submission. Do not present
synthetic demo output as experimental results. If the faculty expects a working phone application, treat
native sensor acquisition and on-device model deployment as the next implementation stage.
