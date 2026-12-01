# Cómo se arman los posteos de PULSO

- `plantilla_base.py`: estilos de marca (negro #0D0D0F, hueso #F4F1EC, naranja #FF5B1F, asfalto #2A2826), el visor (VISOR), el pie con logo (`foot`) y `page()`. Todo lo que está antes de `# ---------- POST 1` es la base reutilizable.
- `ejemplo_semana.py`: ejemplo completo de una semana (7 posteos, carruseles 4:5 de 1080 × 1350) renderizados con Playwright + Chrome.
- Fuente de títulos: Archivo (variable, ancho 125 %, peso 900). Descarga: https://raw.githubusercontent.com/google/fonts/main/ofl/archivo/Archivo%5Bwdth%2Cwght%5D.ttf → ~/.fonts/Archivo.ttf
- Imágenes publicadas: una carpeta por fecha (AAAA-MM-DD/1.png, 2.png…). Se usan como links públicos para Buffer:
  https://raw.githubusercontent.com/quinonezmez-spec/pulso-instagram/main/AAAA-MM-DD/N.png
