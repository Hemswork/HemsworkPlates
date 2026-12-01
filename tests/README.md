# Pruebas

Pruebas fuera del juego: cargan el addon en un cliente de WoW simulado (`wowmock.lua`)
y comprueban placas, panel, healers, estilos, imagenes del mago, placas reutilizadas
y la copia de seguridad de la configuracion.

Necesitan Python 3 y `lupa` (`pip install lupa`). Para pasarlas todas:

```
python tests/run_all.py
```

Esta carpeta no va dentro del zip de las releases.
