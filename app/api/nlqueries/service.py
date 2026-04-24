import os
import json
from typing import Optional
from app.api.nlqueries.schemas import NaturalLanguageQueryRequest, ParsedNLQueryResponse


class NLQueryParserService:
    """
    Servicio para parsear lenguaje natural a acciones.
    
    Este es el punto de abstracción para conectar con un LLM.
    Actualmente retorna un resultado por defecto (mock).
    
    TODO: Implementar conexión con LLM externo (AWS Lambda, OpenAI, etc.)
    """
    
    def __init__(self):
        # TODO: Cargar las credenciales y endpoint del LLM desde variables de entorno
        # self.llm_endpoint = os.getenv("LLM_ENDPOINT")
        # self.llm_api_key = os.getenv("LLM_API_KEY")
        pass
    
    async def parse_natural_language(
        self, 
        query: str,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        radius_km: Optional[float] = None,
        coordinates: Optional[list] = None
    ) -> ParsedNLQueryResponse:
        """
        Parsea una consulta en lenguaje natural.
        
        Args:
            query: Consulta en lenguaje natural
            latitude: Latitud proporcionada por el usuario (opcional)
            longitude: Longitud proporcionada por el usuario (opcional)
            radius_km: Radio en km para consultas de tipo "within_radius" (opcional)
            coordinates: Lista de coordenadas para consultas de tipo "within_polygon" (opcional)
            
        Returns:
            ParsedQueryResponse con la acción y parámetros
        """
        # TODO: Implementar llamada al LLM
        # Ejemplo de implementación futura:
        #
        # payload = {
        #     "query": query,
        #     "context": {
        #         "latitude": latitude,
        #         "longitude": longitude,
        #         "radius_km": radius_km,
        #         "coordinates": coordinates
        #     }
        # }
        # async with aiohttp.ClientSession() as session:
        #     async with session.post(
        #         self.llm_endpoint,
        #         json=payload,
        #         headers={"Authorization": f"Bearer {self.llm_api_key}"}
        #     ) as response:
        #         result = await response.json()
        #         return ParsedQueryResponse(**result)
        
        # Por defecto, retornar un mock para pruebas
        return self._get_default_response(query, latitude, longitude, radius_km, coordinates)
    
    def _get_default_response(
        self,
        query: str,
        latitude: Optional[float] = None,
        longitude: Optional[float] = None,
        radius_km: Optional[float] = None,
        coordinates: Optional[list] = None
    ) -> ParsedNLQueryResponse:
        """
        Retorna respuesta por defecto (mock) para desarrollo.
        
        TODO: Remover cuando se implemente el LLM real
        """
        query_lower = query.lower()
        
        # Detectar tipo de acción basada en palabras clave
        if "radio" in query_lower or "radius" in query_lower or "km" in query_lower:
            return ParsedNLQueryResponse(
                action="within_radius",
                latitude=latitude or 19.43, 
                longitude=longitude or -99.13,
                radius_km= radius_km or 5.0  # Default si no se proporciona
            )
        elif "polígono" in query_lower or "polygon" in query_lower or "área" in query_lower or "area" in query_lower:
            return ParsedNLQueryResponse(
                action="within_polygon",
                latitude=latitude,
                longitude=longitude,
                coordinates=coordinates or [[-103.43,20.6],[-103.23,20.6],[-103.23,20.76],[-103.43,20.76],[-103.43,20.6]]   
            )
        elif "cercano" in query_lower or "nearest" in query_lower or "más cercana" in query_lower:
            return ParsedNLQueryResponse(
                action="nearest_neighbor",
                latitude=latitude or 19.43,
                longitude=longitude or -99.13
            )
        elif "listar todas" in query_lower or "todas las intervenciones" in query_lower or "all interventions" in query_lower:
            return ParsedNLQueryResponse(
                action="get_all"
            )
        else:
            return ParsedNLQueryResponse(
                action="unknown"
            )

query_parser_service = NLQueryParserService()