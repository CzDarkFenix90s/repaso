from rest_framework import serializers

class ServiceTypeSerializer(serializers.Serializer):
    name = serializers.CharField(max_length=120)
    description = serializers.CharField(required=False, allow_blank=True)
    base_price = serializers.FloatField(required=False)
    is_active = serializers.BooleanField(default=True)

class VehicleServiceSerializer(serializers.Serializer):
    vehiculo_id = serializers.IntegerField()        # ID de Vehiculo (Postgres)
    service_type_id = serializers.CharField()       # ObjectId (string) de service_types
    date = serializers.DateField(required=False)    # No se envía desde el cliente; el backend asigna la fecha actual al crear
    kilometers = serializers.IntegerField(required=False)
    cost = serializers.FloatField(required=False)
    notes = serializers.CharField(required=False, allow_blank=True)


#referencia para usar 

#from rest_framework import serializers

#class EjemploMongoSerializer(serializers.Serializer):

    # ✅ Texto
  #  name = serializers.CharField(max_length=120)
 #   description = serializers.CharField(required=False, allow_blank=True)

    # ✅ Booleano
#    is_active = serializers.BooleanField(default=True)

    # ✅ Enteros
    #quantity = serializers.IntegerField(required=False, min_value=0)

    # ✅ Decimales (para dinero exacto)
    #price = serializers.DecimalField(
       # max_digits=10,
      #  decimal_places=2,
     #   required=False
    #)

    # ✅ Float (no recomendado para dinero)
    #rating = serializers.FloatField(required=False)

    # ✅ Fechas
   # date = serializers.DateField(required=False)              # 2026-02-05
   # datetime = serializers.DateTimeField(required=False)

    # ✅ Email y URL
   # email = serializers.EmailField(required=False)
   # website = serializers.URLField(required=False)

    # ✅ Lista de strings
  #  tags = serializers.ListField(
      #  child=serializers.CharField(),
     #   required=False
    #)

    # ✅ Diccionario / JSON
   # metadata = serializers.DictField(required=False)

    # ✅ ENUM (equivalente a TextChoices en Django Models)
  #  class Estado:
        #PENDIENTE = "pendiente"
       # EN_PROCESO = "en_proceso"
      #  FINALIZADO = "finalizado"

     #   CHOICES = [
        #    (PENDIENTE, "Pendiente"),
       #     (EN_PROCESO, "En proceso"),
      #      (FINALIZADO, "Finalizado"),
     #   ]

    #estado = serializers.ChoiceField(
    #    choices=Estado.CHOICES,
   #     default=Estado.PENDIENTE
  #  )

    # ✅ Campo opcional que puede ser null
   # optional_note = serializers.CharField(
   #     required=False,
  #      allow_blank=True,
 #       allow_null=True
#    )

    # ✅ Nested Serializer (objeto embebido)
   # class AddressSerializer(serializers.Serializer):
  #      city = serializers.CharField(max_length=100)
 #       country = serializers.CharField(max_length=100)
#
#    address = AddressSerializer(required=False)

