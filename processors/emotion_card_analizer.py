"""
Alumno(s):
  - Alumno 1:
  - Alumno 2:

DESCRIPCIÓN:
  Clase encargada de implementar el flujo principal de procesamiento
  digital de imágenes para el reconocimiento óptico de marcas (OMR).
  Realiza tareas de preprocesamiento, detección de contornos,
  validación de respuestas y generación de resultados en formato JSON.
"""

class EmotionCardAnalyzer:
  def __init__(self, image_path):
    self.image_path = image_path
    self.original_image = cv2.imread(image_path)
    self.processed_image = None
    self.black_and_white_img = None
    self.contours = []
    self.result_json = {}

  def preprocess_image(self):
    # Cargar imagen, convertir a escala de grises, aplicar filtros, binarizar, etc.
    pass

  def detect_edges_and_contours(self):
    # Detectar bordes y contornos (círculos y cuadrados)
    pass

  def validate_exam(self):
    # Verificar si las marcas en la tarjeta son válidas
    pass

  def generate_image_result(self):
    # Mostrar la imagen original con los contornos dibujados
    if self.original_image is not None:
      cv2_imshow(self.original_image)
    else:
      print("No image available to display.")
    pass

  def generate_json_result(self):
    # Imprimir el resultado en formato JSON
    print(self.result_json)
    pass
