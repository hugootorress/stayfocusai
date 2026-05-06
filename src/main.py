import cv2
import time
import pyttsx3
import threading
import csv
import os
import random
import yaml
from datetime import datetime
from ultralytics import YOLO
from plyer import notification
from pystray import Icon, Menu, MenuItem
from PIL import Image, ImageDraw

# Cambiar al directorio raíz del proyecto
os.chdir(os.path.dirname(os.path.dirname(__file__)))

class SentinelPro:
    def __init__(self):
        self.config = self.cargar_config()
        
        self.model = YOLO(self.config['paths']['model_path'])
        self.inicio_movil = None
        self.ultimo_grito = 0
        self.running = True
        
        self.preparar_csv()
        self.hablar("Iniciando centinela en segundo plano")

    def cargar_config(self):
        with open("config.yaml", "r", encoding="utf-8") as f:
            return yaml.safe_load(f)

    def preparar_csv(self):
        ruta = self.config['paths']['log_file']
        if not os.path.exists(ruta):
            with open(ruta, 'w', newline='', encoding='utf-8') as f:
                writer = csv.writer(f)
                writer.writerow(["Fecha", "Hora", "Duracion_Segundos", "Evento"])

    def registrar_evento(self, duracion):
        ahora = datetime.now()
        with open(self.config['paths']['log_file'], 'a', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow([
                ahora.strftime("%Y-%m-%d"),
                ahora.strftime("%H:%M:%S"),
                round(duracion, 2),
                "Distraccion Movil"
            ])

    def guardar_evidencia(self, frame):
        folder = self.config['paths']['debug_folder']
        if not os.path.exists(folder):
            os.makedirs(folder)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        cv2.imwrite(f"{folder}/evidencia_{timestamp}.jpg", frame)

    def enviar_alerta(self, titulo, mensaje):
        notification.notify(
            title=titulo,
            message=mensaje,
            app_name="StayFocusAI",
            timeout=5
        )
        self.hablar(mensaje)

    def hablar(self, texto):
        def _speak():
            try:
                engine = pyttsx3.init()
                engine.setProperty('rate', 180)
                voices = engine.getProperty('voices')
                for v in voices:
                    if "spanish" in v.name.lower():
                        engine.setProperty('voice', v.id)
                engine.say(texto)
                engine.runAndWait()
                engine.stop()
            except: pass
        threading.Thread(target=_speak, daemon=True).start()

    def bucle_deteccion(self):
        cap = cv2.VideoCapture(self.config['settings']['camera_id'])
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        frame_count = 0

        while self.running and cap.isOpened():
            ret, frame = cap.read()
            if not ret: break

            frame_count += 1
            if frame_count % self.config['settings']['process_every_n_frames'] == 0:
                results = self.model(frame, classes=[67], verbose=False, imgsz=320)
                
                if len(results[0].boxes) > 0:
                    if self.inicio_movil is None:
                        self.inicio_movil = time.time()
                    
                    duracion = time.time() - self.inicio_movil
                    
                    if duracion >= self.config['logic']['mobile_limit_seconds']:
                        if (time.time() - self.ultimo_grito > self.config['logic']['vocal_interval_seconds']):
                            msg = random.choice(self.config['messages']['alerts'])
                            self.enviar_alerta("SENTINEL: DISTRACCIÓN", msg)
                            self.registrar_evento(duracion)
                            self.guardar_evidencia(frame) 
                            self.ultimo_grito = time.time()
                else:
                    self.inicio_movil = None

        cap.release()

    def salir(self, icon):
        self.running = False
        icon.stop()

    def crear_icono(self):
        img = Image.new('RGB', (64, 64), color=(0, 255, 0))
        d = ImageDraw.Draw(img)
        d.text((10, 25), "SENT", fill=(0, 0, 0))
        
        menu = Menu(MenuItem('Salir', self.salir))
        icon = Icon("Sentinel", img, "StayFocusAI ", menu)
        
        threading.Thread(target=self.bucle_deteccion, daemon=True).start()
        icon.run()

if __name__ == "__main__":
    app = SentinelPro()
    app.crear_icono()