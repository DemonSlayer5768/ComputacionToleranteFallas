# 🤖 Integración LLM - OpenAI y Anthropic

## 📋 Conceptos Previos

### ¿Por qué integrar LLM?

- **Análisis más profundo**: El LLM comprende el contexto
- **Recomendaciones inteligentes**: No solo números, sino insights
- **Lenguaje natural**: Genera reportes legibles por humanos
- **Detección de patrones complejos**: Identifica correlaciones sutiles

---

## 🔑 Paso 1: Obtener API Keys

### Option A: OpenAI (GPT-4, GPT-3.5)

1. Ir a: https://platform.openai.com/
2. Sign up o login
3. Crear API Key en: https://platform.openai.com/api-keys
4. Copiar y guardar securo

**Recomendaciones de Modelos:**

| Modelo        | Costo    | Velocidad  | Calidad   | Ideal para        |
| ------------- | -------- | ---------- | --------- | ----------------- |
| gpt-4-turbo   | Alto     | Rápido     | Excelente | Análisis profundo |
| gpt-3.5-turbo | Bajo     | Muy rápido | Muy bueno | Análisis rápidos  |
| gpt-4         | Muy Alto | Normal     | Excelente | Reportes exactos  |

**Precio estimado para restaurante:**

- 1000 análisis/mes con GPT-3.5: ~$1-2 USD

### Option B: Anthropic (Claude)

1. Ir a: https://console.anthropic.com/
2. Sign up o login
3. Crear API Key
4. Copiar y guardar

**Recomendaciones de Modelos:**

| Modelo        | Costo | Ventajas                                |
| ------------- | ----- | --------------------------------------- |
| claude-opus   | Alto  | Más inteligente para análisis complejos |
| claude-sonnet | Medio | Balance costo/calidad                   |
| claude-haiku  | Bajo  | Rápido y económico                      |

---

## 🔐 Paso 2: Configurar Credenciales

### Editar `.env`

```bash
# OpenAI
OPENAI_API_KEY=sk-proj-xxxxxxxxxxxxx
OPENAI_MODEL=gpt-3.5-turbo

# O Anthropic
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxxxx
ANTHROPIC_MODEL=claude-opus
```

**⚠️ NUNCA commitar .env al repositorio**

---

## 💻 Paso 3: Implementar Llamada a LLM

### Opción A: OpenAI

```typescript
// src/services/LLMService.ts

import axios from "axios";

export class LLMService {
  async analyzeWithOpenAI(
    analysisResult: AnalysisResult,
    prompt: string,
  ): Promise<string> {
    try {
      const response = await axios.post(
        "https://api.openai.com/v1/chat/completions",
        {
          model: process.env.OPENAI_MODEL || "gpt-3.5-turbo",
          messages: [
            {
              role: "system",
              content:
                "Eres un experto en operaciones de restaurantes y análisis de inventario.",
            },
            {
              role: "user",
              content: this.buildPrompt(analysisResult, prompt),
            },
          ],
          temperature: 0.7,
          max_tokens: 1000,
        },
        {
          headers: {
            Authorization: `Bearer ${process.env.OPENAI_API_KEY}`,
            "Content-Type": "application/json",
          },
        },
      );

      return response.data.choices[0].message.content;
    } catch (error) {
      logger.error(`Error en OpenAI: ${error}`);
      throw error;
    }
  }

  private buildPrompt(analysis: AnalysisResult, userPrompt: string): string {
    return `
Analiza los siguientes datos operativos del restaurante:

ALERTAS CRÍTICAS:
${analysis.alerts.map((a) => `- [${a.severity}] ${a.itemName}: ${a.description}`).join("\n")}

RECOMENDACIONES:
${analysis.recommendations
  .slice(0, 5)
  .map((r) => `- ${r.itemName}: ${r.reason}`)
  .join("\n")}

PATRONES DE CONSUMO:
${analysis.patterns
  .slice(0, 5)
  .map((p) => `- ${p.itemName}: ${p.avgDaily}/día (${p.trend})`)
  .join("\n")}

TAREA: ${userPrompt}

Por favor proporciona:
1. Análisis ejecutivo (2-3 líneas)
2. 3 recomendaciones prioritarias
3. Estimación de riesgo operativo (BAJO/MEDIO/ALTO)
4. Próximos pasos sugeridos
    `;
  }
}
```

### Opción B: Anthropic

```typescript
// Mismo patrón, pero con endpoint de Anthropic

async analyzeWithAnthropic(analysisResult: AnalysisResult, prompt: string): Promise<string> {
  try {
    const response = await axios.post(
      'https://api.anthropic.com/v1/messages',
      {
        model: process.env.ANTHROPIC_MODEL || 'claude-opus',
        max_tokens: 1024,
        messages: [
          {
            role: 'user',
            content: this.buildPrompt(analysisResult, prompt),
          },
        ],
      },
      {
        headers: {
          'x-api-key': process.env.ANTHROPIC_API_KEY,
          'anthropic-version': '2023-06-01',
        },
      },
    );

    return response.data.content[0].text;
  } catch (error) {
    logger.error(`Error en Anthropic: ${error}`);
    throw error;
  }
}
```

---

## 🎯 Paso 4: Usar en AnalysisService

```typescript
// src/services/AnalysisService.ts

async performCompleteAnalysis(
  inventory: InventoryData,
  sales: SalesData,
  useLLM: boolean = false,
): Promise<AnalysisResult> {
  // ... análisis normal con MCP tools ...

  if (useLLM) {
    const llmService = new LLMService();
    const llmAnalysis = await llmService.analyzeWithOpenAI(
      analysisResult,
      'Proporciona un análisis operativo detallado',
    );

    return {
      ...analysisResult,
      llmAnalysis,
    };
  }

  return analysisResult;
}
```

---

## 📝 Prompts Optimizados

### Prompt 1: Análisis Ejecutivo Rápido

```
Analiza estos datos de restaurante y proporciona:
- 1 frase sobre estado general
- 3 acciones inmediatas
- Estimación de impacto financiero

Datos:
${JSON.stringify(analysis, null, 2)}
```

**Respuesta esperada:**

```
El inventario está en estado CRÍTICO con 3 productos bajo mínimo.

Acciones inmediatas:
1. Comprar Corona Extra y Modelo Especial (inversión ~$18,500)
2. Investigar merma en Modelo Especial (-28%)
3. Aumentar orden de bebidas populares

Costo de no actuar: $15,000/día en ventas perdidas
```

---

### Prompt 2: Detección de Fraude

```
Analiza PATRONES ANORMALES en estos datos:
- ¿Hay discrepancias inexplicables?
- ¿Consumos inusualmente altos?
- ¿Posible merma o robo?

Datos de inventario vs ventas:
${JSON.stringify({ inventory: inv, sales: sales }, null, 2)}

Proporciona:
1. Índice de riesgo (1-10)
2. Ítems sospechosos
3. Recomendaciones de auditoría
```

---

### Prompt 3: Predicción de Demanda

```
Basándote en patrones históricos:
${JSON.stringify(patterns, null, 2)}

Predice para la próxima semana:
1. Top 3 items más vendidos
2. Items en riesgo de agotar
3. Cantidad recomendada de compra

Formato JSON:
{
  "predictions": [
    {"item": "name", "expectedDemand": 150, "confidence": 95}
  ]
}
```

---

### Prompt 4: Optimización de Costos

```
Con estos datos operativos, identifica oportunidades de ahorro:

Análisis actual:
${JSON.stringify(analysis, null, 2)}

Proporciona:
1. % de merma actual vs industria (target: <2%)
2. Items sobre-stocados (costo de capital)
3. Oportunidades negociación con proveedores
4. Estimación de ahorro mensual
```

---

## 📊 Versión Completa del Endpoint con LLM

```typescript
async analyze(req: Request, res: Response): Promise<void> {
  try {
    const { inventory, sales, useLLM = false, llmPrompt } = req.body;

    // Validar
    if (!validateInventoryData(inventory) || !validateSalesData(sales)) {
      res.status(400).json({ success: false, error: 'Datos inválidos' });
      return;
    }

    // Análisis MCP
    const analysisResult = await AnalysisService.performCompleteAnalysis(inventory, sales);

    const response: AnalyzeResponse = {
      success: true,
      data: analysisResult,
      timestamp: new Date(),
    };

    // Opcional: LLM
    if (useLLM) {
      const llmService = new LLMService();
      const provider = process.env.OPENAI_API_KEY ? 'openai' : 'anthropic';

      let llmAnalysis: string;
      if (provider === 'openai') {
        llmAnalysis = await llmService.analyzeWithOpenAI(
          analysisResult,
          llmPrompt || 'Análisis operativo completo',
        );
      } else {
        llmAnalysis = await llmService.analyzeWithAnthropic(
          analysisResult,
          llmPrompt || 'Análisis operativo completo',
        );
      }

      response.llmInsights = {
        analysis: llmAnalysis,
        recommendations: analysisResult.insights,
      };
    }

    res.status(200).json(response);
  } catch (error) {
    logger.error(`Error: ${error}`);
    res.status(500).json({ success: false, error: String(error) });
  }
}
```

---

## 🧪 Testing con Postman

### Request con LLM OpenAI

```json
POST http://localhost:3000/api/analyze

{
  "inventory": {...},
  "sales": {...},
  "useLLM": true,
  "llmPrompt": "Identifica oportunidades de ahorro en operaciones"
}
```

### Response esperada

```json
{
  "success": true,
  "data": {
    "alerts": [...],
    "recommendations": [...],
    "patterns": [...]
  },
  "llmInsights": {
    "analysis": "El análisis muestra que hay 3 áreas críticas: merma en Modelo Especial (28%), stock bajo en Corona Extra, y consumo elevado en Pacífico. Se recomienda investigar la merma inmediatamente y reproveerse de Corona Extra en las próximas 24 horas. La tendencia alcista en Pacífico es positiva y sugiere incrementar orden.",
    "recommendations": [
      "Investigación urgente de merma en Modelo Especial",
      "Reabastecimiento prioritario: Corona Extra",
      "Capitalizar tendencia alcista en Pacífico"
    ]
  },
  "timestamp": "2024-01-15T14:35:22Z"
}
```

---

## 💰 Estimate de Costos

### OpenAI GPT-3.5

- **Input**: $0.0005 / 1K tokens
- **Output**: $0.0015 / 1K tokens
- **Análisis típico**: 500 tokens input + 300 output = $0.001 USD

**Costo mensual (1000 análisis)**: ~$1 USD

### Anthropic Claude

- **Input**: $0.003 / 1K tokens
- **Output**: $0.015 / 1K tokens
- **Análisis típico**: 500 tokens + 300 output = ~$0.007 USD

**Costo mensual (1000 análisis)**: ~$7 USD

---

## 🔒 Buenas Prácticas

### 1. Cache de Respuestas

```typescript
const cache = new Map();

async function analyzeWithCache(key: string, analysis: AnalysisResult) {
  if (cache.has(key)) return cache.get(key);

  const result = await llmService.analyze(analysis);
  cache.set(key, result);

  return result;
}
```

### 2. Rate Limiting

```typescript
import rateLimit from "express-rate-limit";

const llmLimiter = rateLimit({
  windowMs: 60 * 1000, // 1 minuto
  max: 10, // 10 llamadas/minuto
  message: "Demasiadas llamadas a LLM",
});

router.post("/analyze", llmLimiter, analyzeController);
```

### 3. Fallback sin LLM

```typescript
if (useLLM) {
  try {
    response.llmInsights = await callLLM(analysis);
  } catch (error) {
    logger.warn("LLM no disponible, continuando sin insights");
    // Continuar sin LLM
  }
}
```

---

## 📚 Recursos

- OpenAI Docs: https://platform.openai.com/docs/api-reference
- Anthropic Docs: https://docs.anthropic.com/
- Prompt Engineering: https://platform.openai.com/docs/guides/prompt-engineering

---

**¡LLM integrado! Ahora tu sistema tiene inteligencia artificial.** 🤖
