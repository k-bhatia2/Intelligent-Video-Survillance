import numpy as np

def load_weights(weight_file):
    with open(weight_file, "rb") as f:
        weights = np.fromfile(f, dtype=np.float32)
    return weights

weights = load_weights("yolov4.weights")
print(weights.shape)
