from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from firebase_admin import db
from datetime import datetime

class ActividadesAPI(APIView):
    # Definimos el nombre de la colección en Firebase
    collection_name = 'actividades'

    def get(self, request):
        """
        Consulta y retorna todas las actividades existentes.
        """
        ref = db.reference(f'{self.collection_name}')
        data = ref.get()
        
        # Si no hay datos, Firebase retorna None, podemos devolver un diccionario vacío en ese caso
        if data is None:
            data = {}
            
        return Response(data, status=status.HTTP_200_OK)

    def post(self, request):
        """
        Registra una nueva actividad en la base de datos.
        """
        data = request.data
        
        # Validación básica para asegurar que se envían los campos mínimos requeridos
        required_fields = ['titulo', 'descripcion', 'responsable']
        if not all(field in data for field in required_fields):
            return Response(
                {"error": "Faltan campos obligatorios: titulo, descripcion o responsable"}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        ref = db.reference(f'{self.collection_name}')

        # Formatear la fecha actual y agregarla al payload bajo el campo 'fecha_creacion'
        current_time = datetime.now()
        custom_format = current_time.strftime("%d/%m/%Y, %I:%M:%S %p").lower().replace('am', 'a. m.').replace('pm', 'p. m.')
        
        data.update({"fecha_creacion": custom_format})
        
        # push() genera un ID único automáticamente en Firebase
        new_resource = ref.push(data)
        
        return Response({"id": new_resource.key}, status=status.HTTP_201_CREATED)