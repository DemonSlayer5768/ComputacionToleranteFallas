# 📝 Prompts Optimizados para LLM

## 🎯 Principios de Prompts Efectivos

### ❌ MALO - Vague

```
"Analiza este inventario"
```

**Problemas:**

- No hay contexto
- No hay formato esperado
- Respuesta impredecible

---

### ✅ BUENO - Específico

```
Analiza los datos de inventario del restaurante e identifica:
1. Productos en riesgo critico (stock < 30% del máximo)
2. Posibles mermas (discrepancias inventario vs ventas)
3. Tendencias de consumo

Proporciona respuesta en JSON con estructura: {alertas, recomendaciones, riesgos}
```

---

## 🏆 Prompt Templates Optimizados

### 1️⃣ DETECCIÓN DE ANOMALÍAS

**Use case:** Identificar problemas operativos

```prompt
Eres un experto en auditoría operativa de restaurantes.

Analiza estos datos y detecta anomalías:

DATOS:
- Items bajo mínimo: {{lowStockItems}}
- Merma detectada: {{mermaPercentage}}%
- Consumo inusual: {{unusualConsumption}}

INSTRUCCIONES:
1. Classifica anomalías por severidad (CRÍTICA/ALTA/MEDIA/BAJA)
2. Para cada anomalía, proporciona:
   - Descripción clara
   - Posibles causas
   - Acción recomendada inmediata
3. Estima impacto financiero
4. Retorna en JSON

FORMATO RESPUESTA:
{
  "anomalias": [
    {
      "producto": "string",
      "severidad": "CRÍTICA|ALTA|MEDIA|BAJA",
      "descripcion": "string",
      "causas_posibles": ["string"],
      "accion_inmediata": "string",
      "impacto_usd": number
    }
  ],
  "resumen": "string",
  "riesgo_operativo": "ALTO|MEDIO|BAJO"
}
```

**Ejemplo Response:**

```json
{
  "anomalias": [
    {
      "producto": "Modelo Especial",
      "severidad": "CRÍTICA",
      "descripcion": "Merma de 35 cajas equivalente al 28% del stock reportado",
      "causas_posibles": [
        "Robo interno",
        "Error de inventario",
        "Productos defectuosos no registrados"
      ],
      "accion_inmediata": "Auditoría inmediata de almacén, entrevistar staff",
      "impacto_usd": 4025
    }
  ],
  "resumen": "Se detectó 1 anomalía crítica con impacto de $4,025. Requiere investigación urgente.",
  "riesgo_operativo": "ALTO"
}
```

---

### 2️⃣ RECOMENDACIONES INTELIGENTES

**Use case:** Decisiones de compra y operación

```prompt
Como gestor de operaciones, necesito recomendaciones de reabastecimiento inteligentes.

CONTEXTO:
- Presupuesto disponible: {{budget}}
- Margen ganancia promedio: {{margin}}%
- Lead time proveedor: {{leadTime}} días
- Histórico ventas: {{salesHistory}}

DATOS ACTUALES:
{{inventoryStatus}}

TAREA:
1. Prioriza items para comprar (por ROI, urgencia, shelf-life)
2. Calcula cantidades óptimas (balance stock vs capital)
3. Sugiere cronograma de reorden
4. Identifica oportunidades de negociación
5. Retorna en formato ejecutivo

RESTRICCIONES:
- No exceder presupuesto
- Considerar espacio de almacén
- Items perecederos: máx 10 días stock
```

---

### 3️⃣ ANÁLISIS DE TENDENCIAS

**Use case:** Predicción y planificación

```prompt
Predice demanda para los próximos 7 días.

DATOS HISTÓRICOS:
{{pastSalesData}}

FACTORES EXTERNOS:
- Feriados próximos: {{holidays}}
- Eventos: {{events}}
- Promociones planeadas: {{promotions}}

PROPORCIONA:
1. Demanda predicha por item (cantidad + confianza %)
2. Items en riesgo de agotar
3. Items sobre-stocados
4. Recomendaciones de promoción
5. Estimación de ingresos esperados

FORMATO:
{
  "predicciones": [
    {
      "item": "string",
      "demanda_predicha": number,
      "confianza": number(0-100),
      "accion": "RESTOCKEAR|REDUCIR|MANTENER"
    }
  ],
  "items_riesgo": ["string"],
  "ingresos_predichos": number
}
```

---

### 4️⃣ DETECCIÓN DE OPORTUNIDADES

**Use case:** Optimización de costos

```prompt
Identifica oportunidades de ahorro y eficiencia.

DATOS OPERATIVOS:
- Merma actual: {{lossPercent}}%
- Costos de almacenaje: {{storagePercentage}}% del costo
- Rotación promedio: {{turnover}} días
- Proveedores actuales: {{suppliers}}

BENCHMARK INDUSTRIA:
- Merma típica: 2-3%
- Costo almacenaje óptimo: 5-8%
- Rotación ideal: {{idealTurnover}} días

ANALIZA:
1. Brecha vs mejor práctica
2. Causas raíz de ineficiencias
3. Acciones correctivas (prioridad)
4. Estimaciones de ahorro
5. Timeline de implementación

SALIDA:
{
  "oportunidades": [
    {
      "area": "string",
      "problema": "string",
      "solucion": "string",
      "ahorro_estimado": number,
      "dificultad": "FÁCIL|MEDIA|DIFÍCIL",
      "timeline_meses": number
    }
  ],
  "ahorro_total_anual": number,
  "prioridades": ["string"]
}
```

---

### 5️⃣ GENERACIÓN DE REPORTE EJECUTIVO

**Use case:** Reportes diarios/semanales

```prompt
Genera un reporte ejecutivo para gerencia.

DATOS DEL PERÍODO:
{{periodData}}

REPORTE EJECUTIVO DEBE INCLUIR:
1. KPIs principales (en gráficos ASCII):
   - Ingresos vs target
   - Margen bruto
   - Merma %
   - Rotación inventario

2. TOP 3 Éxitos de hoy
   - Items más vendidos
   - Tendencias positivas

3. TOP 3 Alertas
   - Mérmas detectadas
   - Stockouts
   - Anomalías

4. Recomendaciones para mañana
   - Acciones prioritarias
   - Items para promover
   - Items a restockear

5. Salud general del negocio
   - Riesgo operativo
   - Proyección de semana

FORMATO:
Markdown legible para Telegram/Email
Incluir emojis para claridad
Máximo 500 caracteres
```

---

## 🔄 Versiones del Mismo Prompt

### Simple (Rápido, económico)

```
Analiza este inventario:
- Corona: 45/200
- Modelo: 25/180
- Pacifico: 150/200

¿Qué comprar?
```

**Respuesta típica:** 1-2 líneas

---

### Intermedia (Balanceado)

```
Datos inventario:
{{data}}

Identifica:
1. Items bajo stock
2. Tendencias
3. Compras recomendadas

Retorna JSON estructurado.
```

**Respuesta típica:** 500 tokens, bien estructurado

---

### Completa (Detallado, caro)

```
Eres especialista en operaciones de restaurantes.

Análisis profundo:
[Definición completa de task]
[Restricciones]
[Formato esperado]
[Ejemplos]
```

**Respuesta típica:** 1000+ tokens, muy detallado

---

## 📊 Testing de Prompts

### Test 1: Consistencia

```python
# Ejecutar mismo prompt 3 veces
# Verificar variación en respuestas
# Meta: >80% consistencia en recomendaciones
```

### Test 2: Precisión

```python
# Dato conocido: Corona tiene 45 unidades
# Prompt debe mencionarlo en análisis
# Meta: 100% accuracidad en cifras
```

### Test 3: Latencia

```python
# Medir tiempo de respuesta
# GPT-3.5: <3 segundos
# Claude: <5 segundos
```

---

## ⚡ Tips de Optimización

### 1. Few-shot Examples

```prompt
EJEMPLOS:
1. Stock 80%: Mantener
2. Stock 30%: Restock urgente
3. Stock 120%: Reducir

Tu turno: Stock 25% → ?
```

### 2. Role Assignment

```
"Eres un gerente de operaciones veterano con 20 años de experiencia"

Impacto: Respuestas más contextualizadas
```

### 3. Chain of Thought

```
"Antes de responder, piensa paso a paso:
1. ¿Cuál es el problema?
2. ¿Cuáles son los datos relevantes?
3. ¿Qué opciones hay?"
```

### 4. Temperature Control

```typescript
// Análisis crítico: temperature = 0.2 (determinístico)
// Brainstorming: temperature = 0.9 (creativo)
```

---

## 🚨 Prompts a Evitar

### ❌ Sin restricciones

```
"Dame tu mejor análisis"
→ Respuesta puede ser inútil sin contexto
```

### ❌ Demasiado amigable

```
"Hola buddy, ¿podrías ver estos números?"
→ Respuesta pierde foco profesional
```

### ❌ Datos incompletos

```
"Analiza ventas" (sin especificar período, items, etc.)
→ LLM adivinará y fallará
```

---

## 📈 Mejora Continua

### Registrar Feedback

```json
{
  "prompt": "...",
  "respuesta": "...",
  "feedback": "MUY ÚTIL | ÚTIL | POCO ÚTIL | INÚTIL",
  "timestamp": "2024-01-15"
}
```

### Iterar

1. Probar prompt original
2. Medir utilidad
3. Ajustar basado en feedback
4. Re-probar

---

## 📚 Recursos

- OpenAI Prompt Guide: https://platform.openai.com/docs/guides/prompt-engineering
- Anthropic Best Practices: https://docs.anthropic.com/en/docs/build-a-bot
- PromptBase: https://www.promptbase.com/

---

**¡Prompts optimizados = Respuestas útiles = Mejor operación!** 🎯
