import tensorflow as tf
import numpy as np
from PIL import Image
import io
from sklearn.model_selection import train_test_split

# Define a simple CNN model (replace with a more complex model for better accuracy)
def create_model():
    model = tf.keras.models.Sequential([
        tf.keras.layers.Conv2D(32, (3, 3), activation='relu', input_shape=(64, 64, 3)),
        tf.keras.layers.MaxPooling2D((2, 2)),
        tf.keras.layers.Conv2D(64, (3, 3), activation='relu'),
        tf.keras.layers.MaxPooling2D((2, 2)),
        tf.keras.layers.Flatten(),
        tf.keras.layers.Dense(64, activation='relu'),
        tf.keras.layers.Dense(3, activation='softmax')  # 3 classes: healthy, disease1, disease2
    ])
    model.compile(optimizer='adam',
                  loss='categorical_crossentropy',
                  metrics=['accuracy'])
    return model

# Generate synthetic data (replace with real image data and labels)
def generate_synthetic_data(num_samples=100):
    images = []
    labels = []
    for i in range(num_samples):
        # Create a random image (64x64x3)
        img = np.random.randint(0, 256, size=(64, 64, 3), dtype=np.uint8)
        images.append(img)

        # Assign a random label (0, 1, or 2)
        label = np.random.randint(0, 3)
        labels.append(label)

    images = np.array(images)
    labels = np.array(labels)
    return images, labels

# Preprocess the data
def preprocess_data(images, labels):
    # Normalize pixel values to be between 0 and 1
    images = images.astype('float32') / 255.0

    # Convert labels to one-hot encoding
    labels = tf.keras.utils.to_categorical(labels, num_classes=3)

    return images, labels

# Train the model
def train_model(model, images, labels):
    # Split data into training and validation sets
    train_images, val_images, train_labels, val_labels = train_test_split(
        images, labels, test_size=0.2, random_state=42
    )

    model.fit(train_images, train_labels, epochs=10, validation_data=(val_images, val_labels))
    return model

# Example usage:
if __name__ == '__main__':
    # 1. Create the model
    model = create_model()

    # 2. Generate synthetic data
    images, labels = generate_synthetic_data()

    # 3. Preprocess the data
    images, labels = preprocess_data(images, labels)

    # 4. Train the model
    model = train_model(model, images, labels)

    # 5. Save the model (for later use in the mobile app)
    model.save('leaf_disease_model.h5')

    print("Model trained and saved as leaf_disease_model.h5")