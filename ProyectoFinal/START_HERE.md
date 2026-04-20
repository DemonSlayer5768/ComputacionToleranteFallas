# 🚀 EMPEZAR AQUÍ - 5 MINUTOS

## 🎯 Tu objetivo: Ejecutar el servidor y ver MCP Tools funcionando

---

## ⏱️ 5 MINUTOS - SETUP INICIAL

### PASO 1: Instalar (1 minuto)

```bash
npm install
```

✅ Espera a ver: `added X packages`

---

### PASO 2: Configurar (30 segundos)

```bash
# En Windows (Command Prompt)
SET PORT=3000
SET NODE_ENV=development

# O en PowerShell
$env:PORT=3000
$env:NODE_ENV="development"

# O en Mac/Linux
export PORT=3000
export NODE_ENV=development
```

---

### PASO 3: Ejecutar (30 segundos)

```bash
npm run dev
```

✅ Espera a ver:

```
🚀 RESTAURANT AI ASSISTANT - MCP SERVER INICIADO
Servidor: http://localhost:3000
```

---

## 🧪 PRUEBA 1: Health Check (1 minuto)

**En otra terminal:**

```bash
curl http://localhost:3000/api/health
```

✅ Espera a ver:

```json
{ "status": "ok", "timestamp": "...", "uptime": 123 }
```

---

## 🧪 PRUEBA 2: Análisis Completo (2 minutos)

**En otra terminal:**

```bash
curl -X POST http://localhost:3000/api/analyze \
  -H "Content-Type: application/json" \
  -d '{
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
          "unitCost": 120.00,
          "lastUpdated": "2024-01-15T14:30:00Z"
        },
        {
          "id": "beer_002",
          "name": "Modelo Especial",
          "category": "bebida",
          "currentStock": 25,
          "minStock": 40,
          "maxStock": 180,
          "unit": "cajas",
          "unitCost": 115.00,
          "lastUpdated": "2024-01-15T14:30:00Z"
        }
      ],
      "total_value": 45320.00
    },
    "sales": {
      "timestamp": "2024-01-15T14:30:00Z",
      "records": [
        {
          "id": "sale_002",
          "itemId": "beer_002",
          "itemName": "Modelo Especial",
          "quantity": 25,
          "price": 145.00,
          "timestamp": "2024-01-15T12:15:00Z",
          "category": "bebida"
        }
      ],
      "totalSales": 3625.00,
      "totalItems": 25
    },
    "useLLM": false
  }'
```

✅ Espera a ver:

```json
{
  "success": true,
  "data": {
    "alerts": [...],        // ANOMALÍAS DETECTADAS
    "recommendations": [...], // COMPRAS SUGERIDAS
    "patterns": [...],       // TENDENCIAS
    "insights": [...]        // INSIGHTS INTELIGENTES
  }
}
```

---

## 🎊 ¡LISTO! AHORA QUÉ?

### Ver logs detallados:

```bash
tail -f logs/all.log
```

### Ver solo errores:

```bash
tail -f logs/error.log
```

### Probar con más datos:

Editar y ejecutar: `tests/postman_collection.json`

---

## 📖 PRÓXIMOS PASOS (elegir uno):

### Opción A: Entender el Sistema (20 min)

```
LÉE: docs/ARCHITECTURE.md
¿Qué es N8N? ¿MCP? ¿LLM?
```

### Opción B: Setup N8N (30 min)

```
SEGUIR: docs/N8N_SETUP.md
Crear automatización
```

### Opción C: Integrar LLM (15 min)

```
SEGUIR: docs/LLM_INTEGRATION.md
Agregar IA inteligente
```

### Opción D: Debugging

```
REVISAR: docs/DEBUGGING.md
Si algo falla
```

---

## 🔥 PUNTOS CLAVE

✅ **3 MCP Tools funcionando:**

- `analizarInventario()` → Detecta patrones
- `detectarAnomalias()` → Identifica problemas
- `sugerirRestock()` → Recomienda compras

✅ **4 Endpoints HTTP:**

- `POST /api/analyze` → Main (lo que usarás)
- `GET /api/health` → Health check
- `GET /api/version` → Versión
- `POST /api/webhook` → N8N integration

✅ **Completamente Funcional:**

- TypeScript with type safety
- Winston logging
- Performance optimized
- Production-ready

---

## 📞 PROBLEMA?

Revisar:

1. ¿Npm install completó? (`npm install`)
2. ¿Puerto disponible? (no otro proceso en 3000)
3. ¿Logs dicen qué pasó? (`tail logs/error.log`)
4. ¿JSON válido en request?

Leer: `docs/DEBUGGING.md`

---

## ✨ PRÓXIMAS CARACTERÍSTICAS (TODO)

- [ ] Base de datos real (PostgreSQL)
- [ ] Dashboard web
- [ ] Integración con más proveedores
- [ ] Predicción con ML
- [ ] Auditoría automática

---

**¡El sistema está listo! Ahora es tu turno de usarlo.** 🚀

Siguiente: `npm run dev` y probar endpoints.

---

## 🎓 RECURSOS RÁPIDOS

| Archivo                 | Lee esto si...           |
| ----------------------- | ------------------------ |
| README.md               | Quieres visión general   |
| QUICKSTART.md           | Quieres empezar ya       |
| docs/ARCHITECTURE.md    | Quieres entender por qué |
| docs/N8N_SETUP.md       | Quieres automatización   |
| docs/LLM_INTEGRATION.md | Quieres IA avanzada      |
| docs/DEBUGGING.md       | Algo falla               |
| PROJECT_SUMMARY.md      | Quieres resumen completo |

---

## 🎯 ÉXITO = CUANDO VES

```
✅ npm install        → packages added
✅ npm run dev        → Server listening on port 3000
✅ curl /health       → {"status":"ok"}
✅ curl /analyze      → {"success":true,"data":{...}}
✅ logs/all.log       → Muestra requests y responses
```

**Si los 5 checkmarks están verdes = ¡ÉXITO!** 🎉

---

**¡Adelante, capitán! El servidor está listo para despegar.** 🚀✨
