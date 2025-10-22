import torch
import torchvision
import numpy as np
import matplotlib
import sklearn
import tensorboard
from PIL import Image

print("✅ Environnement OK !")
print(f"Python: {__import__('sys').version}")
print(f"PyTorch: {torch.__version__}")
print(f"Torchvision: {torchvision.__version__}")
print(f"CUDA disponible: {torch.cuda.is_available()}")
if torch.cuda.is_available():
    print(f"GPU: {torch.cuda.get_device_name(0)}")
print(f"NumPy: {np.__version__}")
print(f"Matplotlib: {matplotlib.__version__}")
print(f"Scikit-learn: {sklearn.__version__}")
print(f"TensorBoard: {tensorboard.__version__}")
print(f"PIL: {Image.__version__}")