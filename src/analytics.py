import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Cambiar al directorio raíz del proyecto
os.chdir(os.path.dirname(os.path.dirname(__file__)))

def generar_reporte():
    csv_path = "data/stats_productividad.csv"
    
    if not os.path.exists(csv_path) or os.stat(csv_path).st_size == 0:
        print("Error: El archivo 'stats_productividad.csv' no existe o está vacío.")
        return

    df = pd.read_csv(csv_path)
    
    df['Hora_DT'] = pd.to_datetime(df['Hora'], format='%H:%M:%S', errors='coerce')
    df['Hora_Exacta'] = df['Hora_DT'].dt.hour
    df = df.dropna(subset=['Hora_Exacta'])

    fig, axes = plt.subplots(1, 2, figsize=(16, 7))
    sns.set_theme(style="darkgrid")

    sns.countplot(
        data=df, 
        x='Hora_Exacta', 
        hue='Hora_Exacta',
        palette="viridis", 
        legend=False,
        ax=axes[0]
    )
    axes[0].set_title("Frecuencia de Distracciones", fontsize=14, fontweight='bold')
    axes[0].set_xlabel("Hora del Día (24h)")
    axes[0].set_ylabel("Número de Avisos")
    axes[0].set_xticks(range(0, 24))

    stats_tiempo = df.groupby('Hora_Exacta')['Duracion_Segundos'].sum().reset_index()
    
    sns.barplot(
        data=stats_tiempo, 
        x='Hora_Exacta', 
        y='Duracion_Segundos', 
        hue='Hora_Exacta',
        palette="magma", 
        legend=False,
        ax=axes[1]
    )
    axes[1].set_title("Tiempo Total Perdido (Segundos)", fontsize=14, fontweight='bold')
    axes[1].set_xlabel("Hora del Día (24h)")
    axes[1].set_ylabel("Segundos Totales")
    axes[1].set_xticks(range(0, 24))

    plt.suptitle(f"StayFocusAI - Reporte de Productividad ({df['Fecha'].iloc[0]})", fontsize=18, fontweight='black')
    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    
    plt.savefig("reporte_productividad.png", dpi=300) 
    print("¡Dashboard Dual generado: 'reporte_productividad.png'!")

if __name__ == "__main__":
    generar_reporte()