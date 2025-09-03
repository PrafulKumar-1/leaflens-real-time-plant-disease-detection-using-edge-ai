```markdown
# LeafLens: Real-time Plant Disease Detection using Edge AI

## Overview

LeafLens is a mobile-focused project aimed at developing a real-time plant disease detection system. By analyzing images of plant leaves, the application identifies potential diseases using on-device machine learning, enabling timely intervention and improved crop health management. This project leverages edge AI to provide fast and accurate results without relying on a constant internet connection.

## How to Run

1.  **Clone the repository:**

    ```bash
    git clone <repository_url>
    cd LeafLens
    ```

2.  **Install the dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the application:**

    ```bash
    python main.py
    ```

    *Note: This assumes `main.py` is the entry point of your application.  Adjust the command accordingly if your entry point is different.*

## Example Output

Upon providing an image of a plant leaf, the application will analyze the image and output a prediction indicating the presence and type of any detected disease.  The output will typically include:

*   A disease classification (e.g., "Early Blight," "Late Blight," "Healthy").
*   A confidence score associated with the prediction.

For example:

```
Prediction: Early Blight
Confidence: 92%
```

This output indicates that the application has identified Early Blight with a confidence level of 92%.  The application may also provide additional information, such as recommended treatment options, depending on the specific implementation.
```