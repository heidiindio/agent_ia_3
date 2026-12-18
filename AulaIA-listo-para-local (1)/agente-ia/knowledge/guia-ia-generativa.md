# Guía de IA generativa y RAG

Un modelo fundacional se entrena con datos amplios y puede adaptarse a varias tareas. Un modelo de lenguaje grande predice secuencias de texto y puede redactar, resumir y explicar. Sus respuestas pueden parecer seguras incluso cuando contienen errores; por eso conviene contrastar afirmaciones importantes con fuentes.

La generación aumentada por recuperación (RAG) combina búsqueda de documentos con generación. Primero se convierten fragmentos de documentos en vectores semánticos (embeddings) y se guardan en una base vectorial. Ante una pregunta, se busca contenido cercano y se entrega al modelo como contexto. RAG mejora la trazabilidad, pero no garantiza que una respuesta sea correcta. La calidad depende de los documentos, el fragmentado, la búsqueda y la forma de citar.

Los fragmentos demasiado grandes mezclan temas y elevan el costo de contexto. Los muy pequeños pueden perder una definición y su explicación. El solapamiento conserva continuidad entre cortes. En esta práctica se usan 800 caracteres con 120 de solapamiento, aproximadamente 15 %, para mantener párrafos cortos juntos sin duplicar demasiado texto.

Una cita debe señalar el documento de origen real del pasaje recuperado. Si la búsqueda no devuelve evidencia suficiente, el agente debe reconocerlo y evitar inventar referencias.
