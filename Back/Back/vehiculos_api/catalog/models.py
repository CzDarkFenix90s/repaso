from django.db import models

class Marca(models.Model):
    nombre = models.CharField(max_length=120, unique=True)

    def __str__(self):
        return self.nombre

class Vehiculo(models.Model):
    marca = models.ForeignKey(Marca, on_delete=models.PROTECT, related_name="vehiculos")
    modelo = models.CharField(max_length=120)
    anio = models.IntegerField()
    placa = models.CharField(max_length=20, unique=True)
    color = models.CharField(max_length=60, blank=True, default="")
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.marca.nombre} {self.modelo} ({self.placa})"


#referencia para usar segun lo que pida 
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class EjemploCampos(models.Model):
    # ✅ Texto
    nombre = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True, default="")

    # ✅ Booleano (true/false)
    activo = models.BooleanField(default=True)

    # ✅ Enteros (con validaciones)
    edad = models.IntegerField(
        null=True, blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(120)]
    )

    # ✅ Decimales (ideal para dinero / medidas exactas)
    precio = models.DecimalField(
        max_digits=10,  # total de dígitos
        decimal_places=2,  # decimales
        default=0
    )

    # ✅ Flotantes (no recomendado para dinero)
   # puntaje = models.FloatField(default=0)

    # ✅ Fechas y tiempos
  #  fecha = models.DateField(null=True, blank=True)                 # 2026-02-05
 #   hora = models.TimeField(null=True, blank=True)                 # 14:30:00
#    fecha_hora = models.DateTimeField(null=True, blank=True)       # 2026-02-05 14:30
   # creado_en = models.DateTimeField(auto_now_add=True)
    #actualizado_en = models.DateTimeField(auto_now=True)

    # ✅ Choices (estados controlados)
    #class Estado(models.TextChoices):
   #     PENDIENTE = "pendiente", "Pendiente"
  #      EN_PROCESO = "en_proceso", "En proceso"
 #       FINALIZADO = "finalizado", "Finalizado"
#
    #estado = models.CharField(
       # max_length=20,
      #  choices=Estado.choices,
     #   default=Estado.PENDIENTE
    #)

    # ✅ Email y URL
    #email_contacto = models.EmailField(blank=True, default="")
    #sitio_web = models.URLField(blank=True, default="")

    # ✅ JSON (útil para configuraciones)
    #metadata = models.JSONField(default=dict, blank=True)

    # ✅ Relaciones (referencia)
    # marca = models.ForeignKey("Marca", on_delete=models.PROTECT, related_name="ejemplos")

    # ✅ Imagen / Archivo (requiere MEDIA_ROOT/MEDIA_URL en settings)
    # foto = models.ImageField(upload_to="fotos/", null=True, blank=True)
    # archivo = models.FileField(upload_to="archivos/", null=True, blank=True)

    #def __str__(self):
     #   return f"{self.nombre} ({self.estado})"