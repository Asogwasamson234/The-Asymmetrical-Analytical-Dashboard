import matplotlib.gridspec as gridspec
import matplotlib.pyplot as plt
import numpy as np

# 1. Generate Sample Data
months = np.arange(1, 13)
month_labels = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
temperature = np.sin(months * np.pi / 6) * 10 + 20
rainfall = np.cos(months * np.pi / 6 + np.pi) * 150 + 160
emissions = np.random.normal(50, 10, 12)

# 2. Initialize Figure and GridSpec
fig = plt.figure(figsize=(14, 8), facecolor='#f4f4f4')
fig.suptitle('Annual Environmental Overview', fontsize=18, fontweight='bold', y=0.95)
gs = gridspec.GridSpec(2, 3, figure=fig, height_ratios=[2, 1], wspace=0.3, hspace=0.3)

# 3. Main Plot: Spans the entire top row (Climate Data)
ax_main = fig.add_subplot(gs[0, :])
ax_main.set_facecolor('#ffffff')

# Layer 1: Rainfall (Bar)
bar_plot = ax_main.bar(months, rainfall, color='#4A90E2', alpha=0.6, label='Rainfall (mm)')
ax_main.set_ylabel('Rainfall (mm)', color='#4A90E2', fontweight='bold')
ax_main.tick_params(axis='y', labelcolor='#4A90E2')
ax_main.set_xticks(months)
ax_main.set_xticklabels(month_labels)

# Layer 2: Temperature (Line on twin axis)
ax_twin = ax_main.twinx()
line_plot = ax_twin.plot(months, temperature, color='#E94A4A', marker='o', linewidth=3, label='Avg Temp (°C)')
ax_twin.set_ylabel('Temperature (°C)', color='#E94A4A', fontweight='bold')
ax_twin.tick_params(axis='y', labelcolor='#E94A4A')

# 4. Subplot 1: Emissions Distribution
ax_sub1 = fig.add_subplot(gs[1, 0])
ax_sub1.hist(emissions, bins=5, color='#50E3C2', edgecolor='black')
ax_sub1.set_title('Emissions Distribution')
ax_sub1.spines['top'].set_visible(False)
ax_sub1.spines['right'].set_visible(False)

# 5. Subplot 2: Rainfall vs Emissions (Scatter)
ax_sub2 = fig.add_subplot(gs[1, 1:])
scatter = ax_sub2.scatter(rainfall, emissions, c=temperature, cmap='plasma', s=100, alpha=0.8)
ax_sub2.set_title('Rainfall vs. Emissions (Color: Temp)')
ax_sub2.set_xlabel('Rainfall (mm)')
ax_sub2.set_ylabel('Emissions (Index)')
fig.colorbar(scatter, ax=ax_sub2, label='Temp (°C)')

plt.show()
