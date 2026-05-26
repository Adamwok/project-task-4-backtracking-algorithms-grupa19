import pandas as pd
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import os

def generate_3d_surface(csv_path, results_dir):
    if not os.path.exists(csv_path):
        return
    df = pd.read_csv(csv_path)

    def plot_surface(alg_name, filename):
        fig = plt.figure(figsize=(10, 8))
        ax = fig.add_subplot(111, projection='3d')
        sub_df = df[df['Algorithm'] == alg_name]
        if sub_df.empty:
            return
        
        sub_df = sub_df.groupby(['n', 's'])['Time'].mean().reset_index()
        
        X = sub_df['n']
        Y = sub_df['s']
        Z = sub_df['Time']
        
        ax.plot_trisurf(X, Y, Z, cmap='viridis', edgecolor='none')
        ax.set_title(f'Czas obliczeń t=f(n,s) - Algorytm {alg_name}')
        ax.set_xlabel('Liczba wierzchołków (n)')
        ax.set_ylabel('Współczynnik nasycenia (s %)')
        ax.set_zlabel('Czas [s]')
        
        plt.savefig(os.path.join(results_dir, filename))
        plt.close()

    for alg in ['AHS', 'AES', 'AHG', 'AEG']:
        plot_surface(alg, f'wykres_3d_{alg}.png')