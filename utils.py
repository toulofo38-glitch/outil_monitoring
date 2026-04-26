import os
import shutil
import datetime
import tempfile

THRESHOLD_CPU = 80.0
THRESHOLD_RAM = 90.0
THRESHOLD_DISK = 95.0

def get_critical_alerts(cpu, ram, disk):
    alerts = []
    if cpu > THRESHOLD_CPU:
        alerts.append("CPU")
    if ram > THRESHOLD_RAM:
        alerts.append("RAM")
    if disk > THRESHOLD_DISK:
        alerts.append("Disque")
    return alerts

def clean_disk():
    print("Tentative de libération d'espace dans le dossier temporaire...\n")
    try:
        tmp_folder = tempfile.gettempdir()
        files_deleted = 0
        for filename in os.listdir(tmp_folder):
            file_path = os.path.join(tmp_folder, filename)
            try:
                if os.path.isfile(file_path) or os.path.islink(file_path):
                    os.unlink(file_path)
                    files_deleted += 1
            except Exception as e:
                pass
        print(f"Nettoyage effectué. {files_deleted} fichiers supprimés.\n")
    except Exception as e:
        print(f"Erreur lors du nettoyage: {e}")