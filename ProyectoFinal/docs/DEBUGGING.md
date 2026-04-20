# 🔧 Guía de Debugging y Troubleshooting

## 📋 Problemas Comunes y Soluciones

### Error: "Cannot find module 'express'"

**Causa:** Dependencias no instaladas

**Solución:**

```bash
npm install
# O si usa yarn
yarn install
```

---

### Error: "Port 3000 already in use"

**Causa:** Otro proceso está usando el puerto

**Solución - Opción 1: Cambiar puerto**

```bash
PORT=3001 npm run dev
```

**Solución - Opción 2: Liberar puerto (Windows)**

```powershell
# Encontrar proceso en puerto 3000
netstat -ano | findstr :3000

# Matar proceso (ejemplo PID 12345)
taskkill /PID 12345 /F
```

**Solución - Opción 3: Liberar puerto (Mac/Linux)**

```bash
lsof -ti:3000 | xargs kill -9
```

---

### Error: "TypeScript compilation error"

**Causa:** Error de sintaxis o tipos

**Solución:**

```bash
# Compilar y ver errores específicos
npm run build

# Los errores aparecerán en la consola con línea y columna
```

---

### Error: "Cannot POST /api/analyze"

**Causa:** Servidor no está corriendo o ruta incorrecto

**Solución:**

1. Verificar que servidor está corriendo:

```bash
curl http://localhost:3000/api/health
# Debe retornar: {"status":"ok",...}
```

2. Verificar que enviaste datos JSON:

```bash
curl -X POST http://localhost:3000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{...}'  # Reemplazar con JSON válido
```

---

### Error: "Invalid inventory data"

**Causa:** Estructura JSON incorrecta

**Solución:** Validar estructura

```json
// ❌ INCORRECTO - Falta "items"
{
  "inventory": {
    "timestamp": "...",
    "total_value": 1000
  }
}

// ✅ CORRECTO
{
  "inventory": {
    "timestamp": "2024-01-15T14:30:00Z",
    "items": [...],  // Array requerido
    "total_value": 1000
  }
}
```

---

### Error: "LLM API rate limit exceeded"

**Causa:** Demasiadas llamadas a OpenAI/Anthropic

**Solución:**

1. Esperar (rate limit se reseteará)
2. Reducir frecuencia de llamadas
3. Implementar cache:

```typescript
const cache = new Map();

async function callLLMWithCache(key: string, data: any) {
  if (cache.has(key)) return cache.get(key);

  const result = await callLLM(data);
  cache.set(key, result);

  // Limpiar cache cada hora
  setTimeout(() => cache.delete(key), 3600000);

  return result;
}
```

---

### Error: "Cannot connect to N8N"

**Causa:** N8N no está corriendo o URL incorrecta

**Solución:**

1. Verificar N8N está corriendo:

```bash
# Si usas Docker
docker ps | grep n8n

# Acceder a http://localhost:5678
```

2. Test conexión desde Node.js:

```bash
curl -X GET http://localhost:5678/
```

---

## 🔍 DEBUGGING AVANZADO

### 1. Logs Detallados

**Ver todos los logs:**

```bash
tail -f logs/all.log
```

**Ver solo errores:**

```bash
tail -f logs/error.log
```

**Ver logs con color (Windows PowerShell):**

```powershell
Get-Content logs/all.log -Wait
```

---

### 2. Debug en VS Code

**Paso 1:** Abrir archivo `src/index.ts`

**Paso 2:** Click en número de línea para crear breakpoint (punto rojo)

**Paso 3:** Presionar F5 o Debug → Start Debugging

**Paso 4:** Programa se pausará en breakpoint

**Paso 5:** Ver variables en panel "Variables"

**Ejemplo:**

```typescript
// Breakpoint aquí ↓
const analysisResult = await AnalysisService.performCompleteAnalysis(
  inventory,
  sales,
);
// Luego inspeccionar analysisResult
```

---

### 3. Debugger Node.js

**Ejecutar con debugger:**

```bash
node --inspect src/index.ts
```

**Luego abrir:** chrome://inspect

---

### 4. Trace de Request HTTP

**Instalar herramienta:**

```bash
npm install --save-dev winston-http-context
```

**Habilitar logging detallado:**

```typescript
// En index.ts
app.use(express.json({ limit: "50mb" }));

// Agregar después:
app.use((req, res, next) => {
  console.log(`BODY:`, JSON.stringify(req.body, null, 2));
  next();
});
```

---

## 🧪 TESTS DE VALIDACIÓN

### Test 1: ¿Server está activo?

```bash
curl http://localhost:3000/api/health

# Esperado:
# {"status":"ok","timestamp":"...","uptime":123}
```

### Test 2: ¿Datos válidos?

```python
import json

# Validar estructura
data = {
    "inventory": {
        "timestamp": "2024-01-15T14:30:00Z",
        "items": [{"id": "1", "name": "Corona", ...}],
        "total_value": 1000
    },
    "sales": {
        "timestamp": "2024-01-15T14:30:00Z",
        "records": [{"id": "1", "itemId": "1", ...}],
        "totalSales": 100,
        "totalItems": 10
    }
}

# Si no genera error, estructura es válida
print(json.dumps(data))
```

### Test 3: ¿Herramientas MCP ejecutan?

```bash
# Revisar logs después de request
# Debe haber: "MCP Tool: analizarInventario iniciado"
# Debe haber: "MCP Tool: detectarAnomalias iniciado"
# Debe haber: "MCP Tool: sugerirRestock iniciado"

tail logs/all.log | grep "MCP Tool"
```

### Test 4: ¿LLM funciona?

```bash
# Request con useLLM=true
curl -X POST http://localhost:3000/api/analyze \
  -H "Content-Type: application/json" \
  -d '..."useLLM": true...}'

# Revisar response:
# - "llmInsights" debe existir
# - "analysis" debe tener texto
```

---

## 📊 Monitoreo en Producción

### Métricas Clave

```bash
# 1. Memory usage
ps aux | grep node

# 2. CPU usage
top -p $(pgrep -f "node.*index.ts")

# 3. Requests por segundo
grep "GET\|POST" logs/all.log | wc -l / 3600

# 4. Error rate
grep "ERROR" logs/error.log | wc -l
```

---

## 🔧 Optimizaciones Comunes

### 1. Aumentar Timeout

```typescript
// src/index.ts
const timeout = 30000; // 30 segundos

app.post("/analyze", (req, res) => {
  const timer = setTimeout(() => {
    res.status(504).json({ error: "Timeout" });
  }, timeout);

  AnalysisController.analyze(req, res).finally(() => clearTimeout(timer));
});
```

### 2. Cache de Resultados

```typescript
const cache = new Map();

async function performAnalysisWithCache(inventory, sales) {
  const key = JSON.stringify({ inventory, sales });

  if (cache.has(key)) {
    logger.info("Cache hit");
    return cache.get(key);
  }

  const result = await performCompleteAnalysis(inventory, sales);
  cache.set(key, result);

  return result;
}
```

### 3. Batch Processing

```typescript
// Procesar múltiples análisis en paralelo
const results = await Promise.all([
  performCompleteAnalysis(inv1, sales1),
  performCompleteAnalysis(inv2, sales2),
  performCompleteAnalysis(inv3, sales3),
]);
```

---

## 📈 Profiling de Performance

### Usar clinic.js

```bash
npm install --save-dev clinic

# Correr con profiling
clinic doctor -- node src/index.ts

# Generates report en HTML
```

### Usar heap snapshot

```bash
# Crear snapshot de memoria
node --inspect src/index.ts

# En Chrome DevTools → Memory tab → Heap Snapshot
```

---

## 🚀 Deploy Troubleshooting

### Error: "Cannot find ts-node"

**Causa:** ts-node no instalado en producción

**Solución:**

```bash
npm run build  # Generar dist/
npm start      # Ejecutar compilado
```

### Error: "EACCES: permission denied"

**Causa:** Permisos insuficientes en puerto < 1024

**Solución:** Usar puerto > 1024

```bash
PORT=8080 npm start
```

### Error: "Module not found"

**Causa:** Dependencia olvidada

**Solución:**

```bash
npm install <package>
npm install  # Reinstalar todo
```

---

## 📞 Soporte Adicional

### Revisar estos archivos cuando hay problemas:

1. `logs/error.log` - Errores detallados
2. `logs/all.log` - Todos los eventos
3. `src/index.ts` - Servidor principal
4. `.env` - Variables de entorno

### Preguntas frecuentes:

**P: ¿Cómo veo qué está pasando internamente?**
A: Revisar logs o usar debugger (F5)

**P: ¿Por qué mi request retorna timeout?**
A: Aumentar timeout o revisar logs

**P: ¿Cómo sé si LLM está funcionando?**
A: Revisar "llmInsights" en response

**P: ¿Puedo ejecutar sin LLM?**
A: Sí, usar `"useLLM": false`

---

## 🎯 Checklist de Debugging

- [ ] ¿Servidor está corriendo? (`npm run dev`)
- [ ] ¿Puerto disponible? (no otro proceso en 3000)
- [ ] ¿Dependencias instaladas? (`npm install`)
- [ ] ¿.env configurado? (al menos PORT y NODE_ENV)
- [ ] ¿JSON válido en request?
- [ ] ¿Logs limpios sin errores?
- [ ] ¿Health check responde? (`curl /health`)
- [ ] ¿Timestamps usando formato ISO?

---

**¡Debugging resuelto! Si persiste el problema, revisar logs y crear issue.** 🔧
