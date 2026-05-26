#!/bin/bash

echo "Iniciando el despliegue automatico de Don Alberto"

# moverse a la carpeta

cd /home/$USER/moto-api

# traer los cambios desde git
echo"Treayendo la ultima version desde git"
git pull origin master

#activar el entorno virtual
echo "asegurando las dependencias"
source venv/bin/activate
pip install -r requirements.txt --quiet

# reiniciar el servicio de systemd
echo "reiniciando el motor gunicornn"
sudo systemctl restart gigamoto.service

#verificar que este vivo
echo "depliegue completado con exito. el estado actual es:"
sudo systemctl status gigamoto.service | grep "Active:"
