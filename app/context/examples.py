ESTIMATION_EXAMPLES = [
    {
        "meeting_summary": "El cliente necesita una plataforma web de gestión de inventario para 3 bodegas, con roles de usuario y un dashboard de métricas.",
        "estimation": """
## Estimación: Plataforma de Gestión de Inventario

**Resumen:** Plataforma web para gestionar el inventario de 3 bodegas, con control de acceso por roles y un dashboard de métricas.

### Desglose de tareas (40 €/hora):
1. Diseño UI/UX: 40 h → 1.600 €
2. Backend API (CRUD inventario): 60 h → 2.400 €
3. Autenticación y roles: 20 h → 800 €
4. Dashboard con métricas: 30 h → 1.200 €
5. Testing y QA: 25 h → 1.000 €

**Total: 175 h → 7.000 €**
**Equipo recomendado:** 2 desarrolladores full-stack + 1 diseñador UX (part-time)
**Duración estimada:** 6-8 semanas

### Riesgos y supuestos:
- Se asume que no hay integración con un ERP existente.
- Los roles de usuario se limitan a 3 perfiles definidos desde el inicio.
""",
    },
    {
        "meeting_summary": "Una cadena de gimnasios quiere una app móvil de reservas: agenda de clases, pagos con tarjeta y notificaciones push. El diseño aún no existe.",
        "estimation": """
## Estimación: App Móvil de Reservas para Gimnasios

**Resumen:** App móvil multiplataforma para reservar clases, pagar con tarjeta y recibir notificaciones, con su backend y diseño desde cero.

### Desglose de tareas (40 €/hora):
1. Diseño UI/UX (app completa): 50 h → 2.000 €
2. Backend API (clases, reservas, usuarios): 70 h → 2.800 €
3. App móvil iOS/Android (framework multiplataforma): 90 h → 3.600 €
4. Integración de pagos con tarjeta: 25 h → 1.000 €
5. Notificaciones push: 15 h → 600 €
6. Testing y QA: 40 h → 1.600 €

**Total: 290 h → 11.600 €**
**Equipo recomendado:** 2 desarrolladores móviles + 1 backend + 1 diseñador UX
**Duración estimada:** 10-12 semanas

### Riesgos y supuestos:
- Se asume una pasarela de pagos estándar (por ejemplo Stripe), sin pagos recurrentes complejos.
- La publicación en App Store y Google Play puede añadir tiempo por revisiones.
""",
    },
    {
        "meeting_summary": "Una startup pide un sitio web corporativo con blog, formulario de contacto e integración con su CRM. El diseño ya existe en Figma.",
        "estimation": """
## Estimación: Sitio Corporativo con Blog e Integración CRM

**Resumen:** Sitio corporativo de 5 páginas maquetado desde Figma, con blog editable y formulario de contacto conectado al CRM.

### Desglose de tareas (40 €/hora):
1. Maquetación desde Figma (5 páginas): 30 h → 1.200 €
2. Blog con editor de contenido: 25 h → 1.000 €
3. Formulario de contacto + integración CRM: 15 h → 600 €
4. SEO técnico y rendimiento: 10 h → 400 €
5. Testing y QA: 10 h → 400 €

**Total: 90 h → 3.600 €**
**Equipo recomendado:** 1 desarrollador frontend + 1 full-stack (part-time)
**Duración estimada:** 3-4 semanas

### Riesgos y supuestos:
- Se asume que el diseño de Figma está cerrado y no habrá cambios grandes.
- La integración con el CRM depende de que su API esté documentada y disponible.
""",
    },
]