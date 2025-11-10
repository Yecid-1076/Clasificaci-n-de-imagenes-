import cv2
import numpy as np
import os

def mostrar_imagen(imagen, titulo):
    """Muestra una imagen temporalmente"""
    cv2.imshow(titulo, imagen)
    cv2.waitKey(5000)  # Mostrar por 2 segundos
    cv2.destroyAllWindows()

def calcular_brillo_promedio(imagen):
    """Calcula el brillo promedio de una imagen"""
    if len(imagen.shape) == 3:
        gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    else:
        gris = imagen
    return np.mean(gris)

def clasificar_brillo(brillo):
    """Clasifica la imagen segun su brillo promedio"""
    if brillo < 85:
        return "Oscura"
    elif brillo < 170:
        return "Normal"
    else:
        return "Brillante"

def crear_directorio_salida():
    """Crea el directorio para imagenes convertidas si no existe"""
    if not os.path.exists("images.convertidas"):
        os.makedirs("images.convertidas")

def convertir_formatos_color(imagen, nombre_base):
    """Convierte la imagen a diferentes formatos de color"""
    # Mantener RGB (original)
    rgb = imagen
    
    # Convertir a escala de grises
    gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    
    # Convertir a blanco y negro (binarizacion)
    _, blanco_negro = cv2.threshold(gris, 128, 255, cv2.THRESH_BINARY)
    
    # Guardar las conversiones
    cv2.imwrite(f"images.convertidas/{nombre_base}_rgb.jpg", rgb)
    cv2.imwrite(f"images.convertidas/{nombre_base}_gris.jpg", gris)
    cv2.imwrite(f"images.convertidas/{nombre_base}_blanco_negro.jpg", blanco_negro)
    
    return rgb, gris, blanco_negro

def procesar_imagen(ruta_imagen, nombre_imagen):
    """Procesa una imagen individual"""
    print("=" * 60)
    print(f"PROCESANDO: {nombre_imagen}")
    print("=" * 60)
    
    # Leer la imagen
    imagen_original = cv2.imread(ruta_imagen)
    
    if imagen_original is None:
        print(f"Error: No se pudo cargar la imagen {ruta_imagen}")
        return None
    
    # Informacion basica
    formato_original = ruta_imagen.split('.')[-1].upper()
    altura, ancho = imagen_original.shape[:2]
    
    print(f"Formato original: {formato_original}")
    print(f"Dimensiones: {ancho} x {altura} pixeles")
    
    # Mostrar imagen original
    print("\nMostrando imagen ORIGINAL...")
    mostrar_imagen(imagen_original, f"Original: {nombre_imagen}")
    
    # Convertir a diferentes formatos de color
    nombre_base = nombre_imagen.split('.')[0]
    print("\nConvirtiendo a diferentes formatos de color...")
    
    rgb, gris, blanco_negro = convertir_formatos_color(imagen_original, nombre_base)
    
    # Mostrar imagenes convertidas
    print("Mostrando imagen RGB...")
    mostrar_imagen(rgb, "Formato RGB")
    
    print("Mostrando imagen ESCALA DE GRISES...")
    mostrar_imagen(gris, "Escala de Grises")
    
    print("Mostrando imagen BLANCO Y NEGRO...")
    mostrar_imagen(blanco_negro, "Blanco y Negro")
    
    # Calcular brillo y clasificar SOLO POR BRILLO
    print("\n--- CLASIFICACION POR BRILLO ---")
    
    brillo_original = calcular_brillo_promedio(imagen_original)
    brillo_gris = calcular_brillo_promedio(gris)
    brillo_bn = calcular_brillo_promedio(blanco_negro)
    
    clasif_original = clasificar_brillo(brillo_original)
    clasif_gris = clasificar_brillo(brillo_gris)
    clasif_bn = clasificar_brillo(brillo_bn)
    
    print(f"Original:     Brillo = {brillo_original:.2f} -> {clasif_original}")
    print(f"Escala Gris:  Brillo = {brillo_gris:.2f} -> {clasif_gris}")
    print(f"Blanco/Negro: Brillo = {brillo_bn:.2f} -> {clasif_bn}")
    
    print(f"\nImagenes guardadas en:")
    print(f"- images.convertidas/{nombre_base}_rgb.jpg")
    print(f"- images.convertidas/{nombre_base}_gris.jpg") 
    print(f"- images.convertidas/{nombre_base}_blanco_negro.jpg")
    
    return {
        'nombre': nombre_imagen,
        'formato_original': formato_original,
        'dimensiones': (ancho, altura),
        'brillo_original': brillo_original,
        'brillo_gris': brillo_gris,
        'brillo_bn': brillo_bn,
        'clasif_original': clasif_original,
        'clasif_gris': clasif_gris,
        'clasif_bn': clasif_bn
    }

def main():
    """Funcion principal"""
    print("CLASIFICADOR DE IMAGENES POR BRILLO")
    print("CONVERSION: RGB, ESCALA DE GRISES, BLANCO Y NEGRO")
    print("=" * 50)
    
    # Crear directorio de salida
    crear_directorio_salida()
    
    # Lista de imagenes a procesar
    imagenes = [
        "imagen1.png",
        "imagen2.jpg", 
        "imagen3.jpeg"
    ]
    
    resultados = []
    
    # Verificar que existan las imagenes
    print("Verificando archivos...")
    for imagen in imagenes:
        if os.path.exists(imagen):
            print(f"✓ {imagen} - Encontrado")
        else:
            print(f"✗ {imagen} - No encontrado")
    
    print("\nIniciando procesamiento...")
    
    # Procesar cada imagen
    for imagen in imagenes:
        if os.path.exists(imagen):
            resultado = procesar_imagen(imagen, imagen)
            resultados.append(resultado)
            print("\n" + "="*80 + "\n")
        else:
            print(f"ERROR: No se encontro la imagen {imagen}")
    
    # Generar informe final SOLO POR BRILLO
    print("\n" + "=" * 80)
    print("INFORME FINAL - CLASIFICACION POR BRILLO")
    print("=" * 80)
    
    for i, resultado in enumerate(resultados, 1):
        if resultado:
            print(f"\n--- IMAGEN {i}: {resultado['nombre']} ---")
            print(f"Formato original: {resultado['formato_original']}")
            print(f"Dimensiones: {resultado['dimensiones'][0]}x{resultado['dimensiones'][1]}")
            
            print(f"\nCLASIFICACION POR BRILLO:")
            print(f"  Formato RGB:        {resultado['brillo_original']:.2f} - {resultado['clasif_original']}")
            print(f"  Escala de Grises:   {resultado['brillo_gris']:.2f} - {resultado['clasif_gris']}")
            print(f"  Blanco y Negro:     {resultado['brillo_bn']:.2f} - {resultado['clasif_bn']}")
    
    imagenes_procesadas = len([r for r in resultados if r])
    print(f"\n" + "=" * 80)
    print(f"PROCESAMIENTO COMPLETADO: {imagenes_procesadas} imagenes procesadas")
    print("Todas las imagenes convertidas se guardaron en: images.convertidas/")
    print("Formatos generados para cada imagen: RGB, Escala de Grises, Blanco y Negro")

if __name__ == "__main__":
    main()