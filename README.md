# ALEZZA · Estudio de marca

Herramienta para crear flyers, historias, posts y carruseles con la marca de ALEZZA (negro, blanco y rosa `#ff2e93`), y para generar ideas de contenido y de reels.

## Cómo usarlo

- **En el iPhone:** abrí la dirección en Safari, tocá **Compartir** y después **Agregar a pantalla de inicio**. Se instala como una app.
- **En la compu:** abrí `index.html` con cualquier navegador. Funciona sin internet: las tipografías (Geist, DM Sans e IBM Plex Mono, las mismas de alezza.com.ar) y las librerías de descarga van incrustadas, así las imágenes siempre salen con la letra correcta.

## Qué trae

- **Pieza única:** 5 plantillas (servicio y precio, antes y después, consejo, frase, evento) en 3 formatos.
- **Carrusel:** embudo de venta o historia con narrativa, con editor de diapositivas y descarga en ZIP.
- **Ideas:** generador de ideas de contenido y de reels.
- **Medidas de Instagram:** historia 1080×1920, post 1080×1350 (4:5) y cuadrado 1080×1080. El estudio dibuja guías de zonas tapadas o recortadas (no salen en la imagen) y avisa si algo se sale.
- **Guía de marca:** colores, tipografías y reglas.

## Para modificarlo

El código fuente es `src/brand.html`. Después de editarlo, corré:

```
python build.py
```

Eso arma `index.html` con el logo, las tipografías (`fonts/`) y las librerías (`libs/`) incrustados.

## Reglas de contenido

- Solo precios que figuren en alezza.com.ar.
- Nada de porcentajes de valor ni promesas sin respaldo.
- Fotos reales, con la patente difuminada.
