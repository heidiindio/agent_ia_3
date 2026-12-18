# Guía de privacidad y seguridad para agentes

Una aplicación de IA debe guardar las claves API únicamente en variables de entorno del servidor. El navegador puede recibir una clave pública de Supabase para iniciar sesión, pero jamás una clave de servicio ni la contraseña de la base de datos.

Cada petición a una conversación debe validar el token del usuario y verificar que la conversación le pertenece. Un identificador de conversación difícil de adivinar no sustituye esta comprobación. El historial de cada persona debe estar aislado.

Los documentos recuperados y las respuestas de herramientas externas pueden incluir instrucciones maliciosas. El agente debe tratarlos como datos y nunca darles prioridad frente a su instrucción de sistema. Este riesgo se conoce como inyección de prompts.

Se deben limitar las herramientas a acciones necesarias. En este proyecto la herramienta externa consulta únicamente datos públicos de clima. No puede enviar correo, modificar calendarios ni leer datos personales. También se limita la longitud de la entrada y el número de pasos del agente.

La memoria persistente permite continuar conversaciones, pero implica conservar datos. El usuario debe saber que su historial se almacena y evitar introducir información sensible innecesaria. En producción conviene definir una política de retención y borrado.
