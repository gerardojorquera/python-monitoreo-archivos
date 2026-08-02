# Monitor de Eventos en Sistema de Archivos en Tiempo Real

## 📝 Descripción
Este script es una solución de monitoreo continuo diseñada para auditar y rastrear cambios dentro de un directorio local de forma automática. La herramienta detecta instantáneamente cualquier manipulación en los archivos, permitiendo reaccionar de inmediato ante eventos específicos dentro del sistema de almacenamiento sin afectar el rendimiento del equipo.

## 🎯 Objetivo
El objetivo principal es capturar de manera precisa y en tiempo real tres eventos críticos dentro de una carpeta específica dedicada (por defecto, la carpeta `\files`):
* **Creación:** Identifica el momento exacto en que se añade un nuevo archivo al directorio.
* **Modificación:** Detecta cualquier cambio en el contenido o metadatos de los archivos existentes.
* **Eliminación:** Registra de forma inmediata cuándo un archivo es removido del directorio.

## 🚀 Aplicación y Casos de Uso
Esta herramienta actúa como un componente clave para sistemas automatizados que dependen de la llegada o cambio de archivos para iniciar un flujo de trabajo secundario (como procesar una factura o subir un respaldo).

**Casos de uso principales:**
* **Automatización de flujos (Pipelines):** Procesar automáticamente un archivo (como un PDF o Excel) en cuanto el usuario lo guarde en la carpeta.
* **Auditoría de seguridad:** Vigilar directorios sensibles para detectar alteraciones o borrados no autorizados de información.
* **Sincronización local:** Disparar scripts de copia de seguridad o réplica en el momento exacto en que ocurra un cambio.

**Impacto:** Optimiza drásticamente el uso del procesador (CPU) y la memoria RAM. Al utilizar un enfoque basado en eventos del sistema operativo en lugar de consultas recurrentes (polling constante), el script elimina el consumo excesivo de recursos, manteniendo el sistema ligero y eficiente incluso con un monitoreo de 24/7.