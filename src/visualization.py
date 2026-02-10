
import matplotlib.pyplot as plt
import numpy as np

class Visualizer:
    """Generates charts for the toolkit."""
    
    @staticmethod
    def plot_score_distribution(scores: list, output_path: str):
        plt.figure(figsize=(8, 5))
        plt.hist(scores, bins=5, color=\'skyblue\', edgecolor=\'black\')
        plt.title(\'Score Distribution\')
        plt.xlabel(\'Score\')
        plt.ylabel(\'Frequency\')
        plt.savefig(output_path)
        plt.close()
        
    @staticmethod
    def plot_radar_chart(categories: list, values: list, title: str, output_path: str):
        N = len(categories)
        angles = [n / float(N) * 2 * np.pi for n in range(N)]
        angles += angles[:1]
        
        values += values[:1]
        
        ax = plt.subplot(111, polar=True)
        plt.xticks(angles[:-1], categories, color=\'grey\', size=8)
        ax.plot(angles, values, linewidth=1, linestyle=\'solid\')
        ax.fill(angles, values, \'b\', alpha=0.1)
        plt.title(title)
        plt.savefig(output_path)
        plt.close()
