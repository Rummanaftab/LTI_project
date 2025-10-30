import matplotlib.pyplot as plt
import numpy as np

# Data for the models
models = ['AlexNet', 'VGG16', 'VGG19', 'ResNet50']
accuracy = [89, 98, 93, 92]  # Percentage
params = [62, 138, 144, 25.6] # Parameters in Millions
inference_time = [1.0, 1.8, 1.5, 1.3] # Relative time (arbitrary units)

x = np.arange(len(models))  # the label locations
width = 0.25  # the width of the bars

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))

# Plot 1: Accuracy & Parameters
ax1.bar(x - width/2, accuracy, width, label='Accuracy (%)', color='skyblue', edgecolor='black')
ax1.bar(x + width/2, params, width, label='Parameters (Millions)', color='lightcoral', edgecolor='black')
ax1.set_ylabel('Scores')
ax1.set_title('Model Comparison: Accuracy vs. Parameter Count\n(Potato Corp Dataset)')
ax1.set_xticks(x)
ax1.set_xticklabels(models)
ax1.legend(loc='upper left')
ax1.grid(axis='y', linestyle='--', alpha=0.7)

# Add value labels on bars for Accuracy & Params
for i, v in enumerate(accuracy):
    ax1.text(i - width/2, v + 0.5, str(v)+'%', ha='center', va='bottom', fontweight='bold')
for i, v in enumerate(params):
    ax1.text(i + width/2, v + 1, str(v)+'M', ha='center', va='bottom', fontweight='bold')

# Plot 2: Inference Time
bars = ax2.bar(models, inference_time, color='lightgreen', edgecolor='black')
ax2.set_ylabel('Relative Inference Time')
ax2.set_title('Model Comparison: Inference Speed')
ax2.grid(axis='y', linestyle='--', alpha=0.7)

# Add value labels on bars for Inference Time
for bar, v in zip(bars, inference_time):
    ax2.text(bar.get_x() + bar.get_width()/2, v + 0.02, f'{v}s', ha='center', va='bottom', fontweight='bold')

plt.tight_layout()
plt.show()