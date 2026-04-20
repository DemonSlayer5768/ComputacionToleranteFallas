# 📚 ÍNDICE DE DOCUMENTACIÓN

## 🎯 Elige tu camino según tu objetivo

---

## 👨‍💻 "Quiero empezar YA"

**Tiempo: 5 minutos**

1. Lee: [START_HERE.md](./START_HERE.md)
2. Ejecuta: `npm install && npm run dev`
3. Prueba: `curl http://localhost:3000/api/health`

**Siguiente:** [QUICKSTART.md](./QUICKSTART.md)

---

## 🧠 "Quiero ENTENDER cómo funciona"

**Tiempo: 30 minutos**

1. Lee: [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md)
   - ¿Qué es N8N?
   - ¿Qué es MCP?
   - ¿Qué es LLM?
   - Flujo de datos completo

2. Lee: [README.md](./README.md) - Secciones:
   - Arquitectura del Sistema
   - Las 3 Herramientas MCP
   - Integración

**Siguiente:** Elige especialidad (N8N, LLM, o MCP)

---

## 🤖 "Quiero automatizar con N8N"

**Tiempo: 45 minutos**

1. Lee: [docs/N8N_SETUP.md](./docs/N8N_SETUP.md)
   - Instalación (Docker o local)
   - Crear workflow paso-a-paso
   - Conectar a Node.js
   - Configurar alertas (Telegram/Email)

2. Prueba: Crear workflow en N8N
   - Cron trigger cada hora
   - HTTP Request a `/api/analyze`
   - IF condition para alertas críticas
   - Telegram/Email notification

**Siguiente:** [docs/LLM_INTEGRATION.md](./docs/LLM_INTEGRATION.md) para insights

---

## 🧠 "Quiero integrar IA con LLM"

**Tiempo: 30 minutos**

1. Lee: [docs/LLM_INTEGRATION.md](./docs/LLM_INTEGRATION.md)
   - Obtener API key (OpenAI/Anthropic)
   - Configurar credenciales
   - Implementar llamadas

2. Lee: [docs/PROMPTS.md](./docs/PROMPTS.md)
   - Prompts optimizados
   - Ejemplos reales
   - Bug a evitar

3. Prueba: Request con `useLLM: true`

**Siguiente:** Combina N8N + LLM para análisis inteligente

---

## 🔧 "Algo falla o quiero debuggear"

**Tiempo: 15 minutos**

1. Lee: [docs/DEBUGGING.md](./docs/DEBUGGING.md)
   - Problemas comunes y soluciones
   - Cómo ver logs
   - Debug en VS Code
   - Performance profiling

2. Revisar:
   - `logs/error.log` - Errores
   - `logs/all.log` - Todo
   - Console output

3. Si persiste: Crear issue en GitHub

**Contacta:** Support o issue tracker

---

## 📖 "Quiero la visión general completa"

**Tiempo: 1 hora**

Lee en orden:

1. [README.md](./README.md) - Overview
2. [PROJECT_SUMMARY.md](./PROJECT_SUMMARY.md) - Resumen
3. [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md) - Técnico
4. [docs/PROMPTS.md](./docs/PROMPTS.md) - Optimización
5. [docs/DEBUGGING.md](./docs/DEBUGGING.md) - Troubleshooting

**Resultado:** Experto en todo el sistema

---

## 🧪 "Quiero probar todos los endpoints"

**Tiempo: 20 minutos**

1. Importar: `tests/postman_collection.json` en Postman
2. Hay 6 requests pre-configurados:
   - Health Check
   - Get Version
   - Analyze - Basic
   - Analyze - Con merma
   - Analyze - Con LLM
   - Webhook - N8N

3. O usar: `tests/ADVANCED_EXAMPLES.http`
   - Copiar request completo con curl

**Siguiente:** Customizar requests para tus datos

---

## 📁 ESTRUCTURA DE CARPETAS

```
restaurant-ai-assistant/
│
├── 🚀 START_HERE.md          ← EMPIEZA AQUÍ (5 min)
├── 📖 README.md              ← Visión general completa
├── ⚡ QUICKSTART.md          ← Quick setup (10 min)
├── 📊 PROJECT_SUMMARY.md     ← Resumen del proyecto
├── 📚 THIS_FILE              ← Índice (estás aquî)
│
├── src/                       ← CÓDIGO FUENTE
│   ├── index.ts             ← Servidor principal
│   ├── tools/               ← 3 MCP Tools
│   ├── services/            ← Orquestación
│   ├── controllers/         ← Endpoints HTTP
│   ├── routes/              ← Rutas
│   └── utils/               ← Helpers
│
├── docs/                      ← DOCUMENTACIÓN DETALLADA
│   ├── ARCHITECTURE.md      ← Explicación educativa
│   ├── N8N_SETUP.md        ← Automatización
│   ├── LLM_INTEGRATION.md  ← IA avanzada
│   ├── PROMPTS.md          ← Optimización de prompts
│   └── DEBUGGING.md        ← Troubleshooting
│
├── tests/                     ← TESTING
│   ├── postman_collection.json
│   └── ADVANCED_EXAMPLES.http
│
├── data/                      ← EJEMPLOS
│   ├── inventory_example.json
│   └── sales_example.json
│
└── .vscode/                   ← CONFIGURACIÓN IDE
    ├── launch.json
    ├── settings.json
    └── extensions.json
```

---

## 🎓 MATRIZ DE CONOCIMIENTO

| Tema           | Novato     | Intermedio      | Experto            |
| -------------- | ---------- | --------------- | ------------------ |
| **Node.js**    | START_HERE | QUICKSTART      | Refactor code      |
| **MCP**        | README     | ARCHITECTURE    | Crear nuevas tools |
| **N8N**        | N8N_SETUP  | N8N_SETUP       | Workflow avanzados |
| **LLM**        | README     | LLM_INTEGRATION | Fine-tuning        |
| **TypeScript** | README     | Leer src/       | Agregar tipos      |
| **Debugging**  | DEBUGGING  | Leer logs       | Profiling          |

---

## 🚀 RUTAS DE APRENDIZAJE

### Ruta 1: "Quiero usarlo rápido"

```
START_HERE.md
    ↓
npm run dev
    ↓
curl /analyze
    ↓
DONE! ✅
```

### Ruta 2: "Quiero entenderlo"

```
START_HERE.md
    ↓
README.md
    ↓
ARCHITECTURE.md
    ↓
Leer código en src/
    ↓
MASTER! 🎓
```

### Ruta 3: "Quiero automatizarlo"

```
START_HERE.md
    ↓
npm run dev
    ↓
N8N_SETUP.md
    ↓
Crear workflow
    ↓
Telegram alerts!  📱
```

### Ruta 4: "Quiero hacerlo inteligente"

```
START_HERE.md
    ↓
N8N_SETUP.md
    ↓
LLM_INTEGRATION.md
    ↓
PROMPTS.md
    ↓
AI-powered restaurant! 🤖
```

---

## 📈 CURVA DE APRENDIZAJE

```
Complejidad
    ↑
    │     ╱── Crear nuevas tools
    │   ╱──── LLM avanzado
    │ ╱────── N8N workflows complejos
    ├────── Leer ARCHITECTURE
    │     ╱─ LLM básico
    │   ╱─── N8N setup
    │ ╱───── Leer README
    ├─────── npm run dev
    │       START_HERE
    │
    └─────────────────→ Tiempo
      5m  30m  1h 2h 4h
```

---

## ✅ CHECKLIST DE APRENDIZAJE

- [ ] Ejecuté `npm install`
- [ ] Ejecuté `npm run dev`
- [ ] Vi servidor corriendo
- [ ] Hice request a `/health`
- [ ] Hice request a `/analyze`
- [ ] Entendí las 3 MCP tools
- [ ] Leí ARCHITECTURE.md
- [ ] Entendí qué es N8N
- [ ] Entendí qué es MCP
- [ ] Entendí qué es LLM
- [ ] Setup N8N (opcional)
- [ ] Setup LLM (opcional)
- [ ] Creé workflow N8N (opcional)
- [ ] Leí todo el código (optional)
- [ ] Estoy listo para producción 🚀

---

## 🎁 BONUS RESOURCES

### Documentación Externa

- [Express Docs](https://expressjs.com)
- [TypeScript Handbook](https://www.typescriptlang.org/docs)
- [N8N Docs](https://docs.n8n.io)
- [OpenAI API](https://platform.openai.com/docs)
- [Anthropic Claude](https://docs.anthropic.com)

### Comunidades

- N8N Community: https://community.n8n.io
- Stack Overflow: [node.js](https://stackoverflow.com/questions/tagged/node.js)
- GitHub Discussions

---

## 🎯 TU PRÓXIMO PASO

**Si es tu PRIMERA VEZ:**
→ Lee [START_HERE.md](./START_HERE.md) (5 min)
→ Ejecuta: `npm install && npm run dev`

**Si quieres ENTENDER:**
→ Lee [docs/ARCHITECTURE.md](./docs/ARCHITECTURE.md)

**Si quieres AUTOMATIZAR:**
→ Lee [docs/N8N_SETUP.md](./docs/N8N_SETUP.md)

**Si algo FALLA:**
→ Lee [docs/DEBUGGING.md](./docs/DEBUGGING.md)

---

**¡Bienvenido al Restaurant AI Assistant! Elige tu camino y comienza.** 🚀

---

_Última actualización: Enero 2024_
_Versión: 1.0.0_
