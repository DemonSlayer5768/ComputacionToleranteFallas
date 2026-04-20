# 🍕 Restaurant AI Assistant - Sistema Inteligente de Operación

## 📋 Descripción General

**Restaurant AI Assistant** es un sistema completo de análisis operativo para restaurantes/bares que integra:

- **N8N**: Automatización de flujos de trabajo
- **Node.js/Express**: Servidor backend profesional
- **MCP (Model Context Protocol)**: 3 herramientas especializadas de análisis
- **LLM (OpenAI/Anthropic)**: Generación de insights inteligentes
- **TypeScript**: Type-safety en toda la aplicación

### 🎯 Objetivos del Sistema

- ✅ Analizar inventario en tiempo real
- ✅ Detectar mermas y anomalías
- ✅ Sugerir reordenamientos automáticos
- ✅ Generar alertas y recomendaciones
- ✅ Integrar con N8N para automatización
- ✅ Usar LLM para insights avanzados

---

## 🏗️ Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│                          N8N WORKFLOW                        │
│  (Cron Trigger → HTTP Request → Node.js → Email/Telegram)  │
└──────────────────────┬──────────────────────────────────────┘
                       │
                       ▼
┌──────────────────────────────────────┐
│   Express Server (Port 3000)         │
│  ┌────────────────────────────────┐ │
│  │   POST /api/analyze            │ │
│  │   GET  /api/health             │ │
│  │   GET  /api/version            │ │
│  │   POST /api/webhook            │ │
│  └────────────────────────────────┘ │
└──────────────┬───────────────────────┘
               │
      ┌────────┴─────────┬──────────────┐
      ▼                  ▼              ▼
┌──────────────┐ ┌─────────────┐ ┌──────────────┐
│analizarInv   │ │detectarAnom  │ │sugerirRestock│
│(MCP Tool 1)  │ │(MCP Tool 2)  │ │(MCP Tool 3)  │
│              │ │              │ │              │
│Patrones      │ │Mermas/Stock  │ │Recomendaciones
│Consumo       │ │Bajo/Alto     │ │Compra        │
└──────────────┘ └─────────────┘ └──────────────┘
      │                  │              │
      └──────────────────┼──────────────┘
                         ▼
            ┌─────────────────────────┐
            │  AnalysisService        │
            │  (Orquestación)         │
            └─────────────────────────┘
                         │
                    ┌────┴────┐
                    ▼         ▼
             ┌──────────┐  ┌──────────┐
             │ LLM Call │  │Database  │
             │(Optional)│  │(Future)  │
             └──────────┘  └──────────┘
```

---

## 📦 Estructura del Proyecto

```
restaurant-ai-assistant/
│
├── src/
│   ├── index.ts                 # Servidor Express principal
│   │
│   ├── interfaces/
│   │   └── types.ts             # TypeScript interfaces
│   │
│   ├── tools/                   # Herramientas MCP
│   │   ├── analizarInventario.ts
│   │   ├── detectarAnomalias.ts
│   │   └── sugerirRestock.ts
│   │
│   ├── services/
│   │   └── AnalysisService.ts   # Orquestación de herramientas
│   │
│   ├── controllers/
│   │   └── AnalysisController.ts # Endpoints HTTP
│   │
│   ├── routes/
│   │   └── api.ts               # Rutas Express
│   │
│   └── utils/
│       ├── logger.ts            # Winston logger
│       └── helpers.ts           # Utilidades
│
├── tests/                       # Tests (próximamente)
│
├── n8n/                         # Workflows de N8N
│   └── recipes/
│
├── data/
│   ├── inventory_example.json   # Datos de ejemplo
│   └── sales_example.json
│
├── docs/                        # Documentación
│   ├── PROMPTS.md
│   ├── N8N_SETUP.md
│   └── LLM_INTEGRATION.md
│
├── package.json
├── tsconfig.json
└── .env.example
```

---

## 🚀 GUÍA RÁPIDA DE INICIO

### 1️⃣ Instalación

```bash
# 1. Clonar o descargar el proyecto
cd restaurant-ai-assistant

# 2. Instalar dependencias
npm install

# 3. Crear archivo .env
cp .env.example .env

# 4. (Opcional) Configurar OpenAI o Anthropic
# Editar .env y agregar claves API
```

### 2️⃣ Ejecutar en Desarrollo

```bash
npm run dev
```

✅ El servidor iniciará en `http://localhost:3000`

### 3️⃣ Probar Endpoints

```bash
# Health check
curl http://localhost:3000/api/health

# Versión
curl http://localhost:3000/api/version

# Análisis completo
curl -X POST http://localhost:3000/api/analyze \
  -H "Content-Type: application/json" \
  -d @data/request_example.json
```

---

## 🧠 LAS 3 HERRAMIENTAS MCP

### 1️⃣ **analizarInventario()**

**¿Qué hace?** Procesa datos de inventario y detecta patrones de consumo.

**Input:**

```typescript
{
  timestamp: Date,
  items: InventoryItem[], // Array de items with stock data
  total_value: number
}
```

**Output:**

```typescript
{
  patterns: ConsumptionPattern[],  // Tendencias diarias
  statistics: {
    totalItems: number,
    averageStockLevel: number,     // % promedio
    itemsLowStock: number,
    itemsOptimalStock: number,
    itemsOverstock: number
  }
}
```

**Ejemplo:**

```json
{
  "itemId": "beer_001",
  "itemName": "Corona Extra",
  "avgDaily": 15.5,
  "trend": "increasing",
  "daysSupply": 3
}
```

---

### 2️⃣ **detectarAnomalias()**

**¿Qué hace?** Identifica mermas, stocks críticos y comportamientos anormales.

**Input:**

```typescript
{
  inventory: InventoryData,
  sales: SalesData
}
```

**Output:**

```typescript
{
  anomalies: [
    {
      type: 'merma' | 'bajo_stock' | 'alto_consumo' | 'discrepancia',
      severity: 'info' | 'warning' | 'critical',
      itemId: string,
      itemName: string,
      description: string,
      value?: number,
      percentage?: number
    }
  ]
}
```

**Ejemplo Real - Merma Detectada:**

```json
{
  "type": "merma",
  "severity": "critical",
  "itemId": "beer_002",
  "itemName": "Modelo Especial",
  "description": "Posible merma: pérdida estimada de 35 cajas",
  "value": 35,
  "percentage": 28.5
}
```

---

### 3️⃣ **sugerirRestock()**

**¿Qué hace?** Genera recomendaciones de compra basadas en consumo y niveles.

**Input:**

```typescript
{
  inventory: InventoryData,
  sales: SalesData
}
```

**Output:**

```typescript
{
  suggestions: [
    {
      itemId: string,
      itemName: string,
      currentStock: number,
      recommendedQuantity: number,
      estimatedCost: number,
      reason: string,
      priority: "low" | "medium" | "high",
    },
  ];
}
```

**Ejemplo Real - Restock Sugerido:**

```json
{
  "itemId": "beer_002",
  "itemName": "Modelo Especial",
  "currentStock": 25,
  "recommendedQuantity": 155,
  "estimatedCost": 17825.0,
  "reason": "Stock crítico: solo quedan 25/40 cajas",
  "priority": "high"
}
```

---

## 📊 REQUEST COMPLETO DE EJEMPLO

**POST /api/analyze**

```json
{
  "inventory": {
    "timestamp": "2024-01-15T14:30:00Z",
    "items": [
      {
        "id": "beer_001",
        "name": "Corona Extra",
        "category": "bebida",
        "currentStock": 45,
        "minStock": 50,
        "maxStock": 200,
        "unit": "cajas",
        "unitCost": 120.0,
        "lastUpdated": "2024-01-15T14:30:00Z"
      }
    ],
    "total_value": 45320.0
  },
  "sales": {
    "timestamp": "2024-01-15T14:30:00Z",
    "records": [
      {
        "id": "sale_001",
        "itemId": "beer_001",
        "itemName": "Corona Extra",
        "quantity": 12,
        "price": 150.0,
        "timestamp": "2024-01-15T12:00:00Z",
        "category": "bebida"
      }
    ],
    "totalSales": 593.0,
    "totalItems": 93
  },
  "useLLM": false,
  "period": "daily"
}
```

---

## 📈 RESPONSE COMPLETO

```json
{
  "success": true,
  "data": {
    "alerts": [
      {
        "type": "bajo_stock",
        "severity": "critical",
        "itemId": "beer_002",
        "itemName": "Modelo Especial",
        "description": "Stock por debajo del mínimo: 25/40 cajas",
        "value": -15,
        "percentage": -37.5
      }
    ],
    "recommendations": [
      {
        "itemId": "beer_002",
        "itemName": "Modelo Especial",
        "currentStock": 25,
        "recommendedQuantity": 155,
        "estimatedCost": 17825.0,
        "reason": "Stock crítico: solo quedan 25/40 cajas",
        "priority": "high"
      }
    ],
    "patterns": [
      {
        "itemId": "beer_001",
        "itemName": "Corona Extra",
        "avgDaily": 15.5,
        "trend": "increasing",
        "daysSupply": 3
      }
    ],
    "summary": "Resumen Operativo:\n- Alertas Críticas: 1\n- Advertencias: 2\n- Items para reabastecer (alta prioridad): 1\n- Patrones de consumo detectados: 7",
    "insights": [
      "📉 STOCK CRÍTICO: 2 producto(s) por debajo del mínimo",
      "📈 TENDENCIA ALCISTA: 3 producto(s) con consumo en aumento",
      "💰 INVERSIÓN SUGERIDA: $18,500 para reabastecimiento",
      "🚨 URGENCIA: Modelo Especial, Corona Extra se agotan en ≤2 días",
      "⚠️ Salud del inventario: REGULAR (requiere supervisión)"
    ]
  },
  "timestamp": "2024-01-15T14:35:22Z"
}
```

---

## 🔗 INTEGRACIÓN CON N8N

Ver: [N8N_SETUP.md](./docs/N8N_SETUP.md)

**Flujo básico N8N:**

1. **Trigger** (Cron) - Cada hora
2. **HTTP Request** - POST a `/api/analyze`
3. **IF** - Analizar si hay alertas críticas
4. **Webhook** - Enviar a Telegram/Email
5. **Function** - Procesar respuesta

---

## 🤖 INTEGRACIÓN CON LLM

Ver: [LLM_INTEGRATION.md](./docs/LLM_INTEGRATION.md)

**Paso 1: Configurar credenciales**

```bash
# .env
OPENAI_API_KEY=sk-...
# O
ANTHROPIC_API_KEY=sk-ant-...
```

**Paso 2: Usar en request**

```json
{
  "inventory": {...},
  "sales": {...},
  "useLLM": true
}
```

**Respuesta con LLM:**

```json
{
  "success": true,
  "data": {...},
  "llmInsights": {
    "analysis": "El modelo detectó anomalías en...",
    "recommendations": ["Revisar mermas", "Procesar compras", ...]
  }
}
```

---

## 📝 UNIT TESTS

```bash
npm run test
npm run test:watch
```

---

## 🛠️ COMPILAR PARA PRODUCCIÓN

```bash
# Build
npm run build

# Ejecutar compilado
npm start
```

Genera carpeta `dist/` con código compilado.

---

## 📚 CONCEPTOS CLAVE

### ¿Qué es MCP?

**Model Context Protocol** es un protocolo estándar que permite:

- Comunicación entre LLM y herramientas externas
- Definir herramientas con inputs/outputs claros
- Permitir que el LLM "elija" qué herramienta usar

**En nuestro caso:**

- 3 herramientas MCP encapsuladas en Node.js
- LLM puede llamarlas para análisis avanzado
- Cada herramienta retorna datos estructurados

### ¿Qué es N8N?

**N8N** es una plataforma de automatización que:

- Conecta aplicaciones sin código
- Ejecuta workflows en cronogramas
- Integra con cientos de servicios
- Envía webhooks a nuestro servidor

### Integración N8N → Node.js → LLM

```
N8N (Trigger)
    ↓
HTTP POST /api/analyze
    ↓
MCP Tools ejecutadas
    ↓
Si useLLM=true:
  LLM analiza resultados
    ↓
Respuesta JSON
    ↓
N8N procesa y actúa
```

---

## 🐛 DEBUGGING

**Logs en tiempo real:**

```bash
tail -f logs/all.log
tail -f logs/error.log
```

**VS Code Debug Config** (`.vscode/launch.json`):

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "type": "node",
      "request": "launch",
      "name": "Debug",
      "program": "${workspaceFolder}/src/index.ts",
      "preLaunchTask": "tsc: build",
      "outFiles": ["${workspaceFolder}/dist/**/*.js"]
    }
  ]
}
```

---

## 📖 DOCUMENTACIÓN ADICIONAL

- [PROMPTS.md](./docs/PROMPTS.md) - Prompts optimizados para LLM
- [N8N_SETUP.md](./docs/N8N_SETUP.md) - Guía completa de N8N
- [LLM_INTEGRATION.md](./docs/LLM_INTEGRATION.md) - Integración OpenAI/Anthropic
- [ARCHITECTURE.md](./docs/ARCHITECTURE.md) - Detalles técnicos

---

## 🎓 CASOS DE USO

### Caso 1: Restaurante Bar Automatizado

- Cada hora: Analizar inventario
- Si hay merma: Enviar alerta a gerente por Telegram
- Si stock bajo: Procesar compra automática

### Caso 2: Cadena de Restaurants

- Central recibe datos de 10 sucursales
- Sistema genera reportes comparativos
- LLM detecta patrones entre sucursales

### Caso 3: Control de Calidad

- Comparar mermas esperadas vs reales
- Alertar sobre disparidades
- Investigar causas automáticamente

---

## 📞 SOPORTE

- **Issues**: Abrir issue en GitHub
- **Docs**: Ver carpeta `docs/`
- **Logs**: Revisar `logs/`

---

## 📄 LICENCIA

MIT

---

**¡Listo para empezar! 🚀**

```bash
npm install && npm run dev
```
