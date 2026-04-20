# 🔧 Instalación y Configuración de N8N

## 📋 Opción 1: Docker (Recomendado)

### Paso 1: Instalar Docker

Descargar desde: https://www.docker.com/products/docker-desktop

### Paso 2: Crear Docker Compose

Crear archivo `docker-compose.yml`:

```yaml
version: "3.8"

services:
  n8n:
    image: n8nio/n8n:latest
    container_name: n8n_restaurant
    ports:
      - "5678:5678"
    environment:
      - N8N_BASIC_AUTH_ACTIVE=true
      - N8N_BASIC_AUTH_USER=admin
      - N8N_BASIC_AUTH_PASSWORD=your_secure_password_here
      - N8N_HOST=localhost
      - N8N_PORT=5678
      - N8N_PROTOCOL=http
      - WEBHOOK_URL=http://localhost:5678/
    volumes:
      - ./n8n_data:/home/node/.n8n
    restart: unless-stopped

  # (Opcional) PostgreSQL para N8N
  postgres:
    image: postgres:15
    container_name: n8n_db
    environment:
      - POSTGRES_USER=n8n
      - POSTGRES_PASSWORD=secure_password
      - POSTGRES_DB=n8n
    volumes:
      - ./postgres_data:/var/lib/postgresql/data
    restart: unless-stopped
```

### Paso 3: Ejecutar

```bash
docker-compose up -d

# Verificar que está corriendo
docker ps

# Logs en vivo
docker-compose logs -f n8n
```

### Paso 4: Acceder

- URL: http://localhost:5678
- Usuario: admin
- Contraseña: your_secure_password_here

---

## 📋 Opción 2: Instalación Local (Node.js)

```bash
# Instalar N8N globalmente
npm install -g n8n

# Ejecutar
n8n

# Acceder a http://localhost:5678
```

---

## 🎯 Crear Workflow - Guía Paso a Paso

### PASO 1: Crear nuevo Workflow

1. Click en "+ New Workflow"
2. Nombrar: "Restaurant Analysis Daily"
3. Click en "+" para agregar primer nodo

---

### PASO 2: Trigger (Cron Job)

1. Buscar nodo "Cron"
2. Configurar:
   - **Trigger Type**: Every hour
   - **Hour**: Every hour
   - **Minute**: At minute 0

```
┌─────────────────────────────────────┐
│          CRON TRIGGER               │
│  Every hour at minute 0             │
└──────────┬──────────────────────────┘
           │
           ▼
```

---

### PASO 3: HTTP Request a Node.js

1. Agregar nodo "HTTP Request"
2. Conectar desde Cron
3. Configurar:

**URL:**

```
http://localhost:3000/api/analyze
```

**Method:** POST

**Headers:**

```
Content-Type: application/json
```

**Body:**

```json
{
  "inventory": {
    "timestamp": "{{ $now.toIso() }}",
    "items": [
      {
        "id": "beer_001",
        "name": "Corona Extra",
        "category": "bebida",
        "currentStock": "={{ Math.floor(Math.random() * 100) + 30 }}",
        "minStock": 50,
        "maxStock": 200,
        "unit": "cajas",
        "unitCost": 120.0,
        "lastUpdated": "{{ $now.toIso() }}"
      },
      {
        "id": "beer_002",
        "name": "Modelo Especial",
        "category": "bebida",
        "currentStock": "={{ Math.floor(Math.random() * 150) }}",
        "minStock": 40,
        "maxStock": 180,
        "unit": "cajas",
        "unitCost": 115.0,
        "lastUpdated": "{{ $now.toIso() }}"
      }
    ],
    "total_value": "={{ Math.random() * 50000 }}"
  },
  "sales": {
    "timestamp": "{{ $now.toIso() }}",
    "records": [
      {
        "id": "sale_001",
        "itemId": "beer_001",
        "itemName": "Corona Extra",
        "quantity": 12,
        "price": 150.0,
        "timestamp": "{{ $now.toIso() }}",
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

```
┌─────────────────────────────────────┐
│       CRON TRIGGER                  │
└──────────┬──────────────────────────┘
           │
           ▼
┌─────────────────────────────────────┐
│      HTTP REQUEST                   │
│  POST /api/analyze                  │
│  http://localhost:3000              │
└──────────┬──────────────────────────┘
           │
           ▼
```

---

### PASO 4: IF - Verificar Alertas Críticas

1. Agregar nodo "IF"
2. Conectar desde HTTP Request
3. Configurar condición:

```
{{ $json.body.data.alerts | filter(x => x.severity === 'critical') | length > 0 }}
```

**Action:** Split Workflow

```
              HTTP REQUEST
                   │
                   ▼
         ┌─────────────────┐
         │       IF        │
         │  Hay críticos?  │
         └────┬────────┬───┘
              │ SÍ     │ NO
              ▼        ▼
         [TELEGRAM]  [END]
```

---

### PASO 5: Telegram Notification (SI hay críticos)

1. Buscar nodo "Telegram"
2. Crear cuenta en BotFather: https://t.me/BotFather
3. Obtener `BOT_TOKEN` y `CHAT_ID`
4. Configurar:

**Bot Token:** Tu token de BotFather
**Chat ID:** Tu chat ID
**Message Format:**

```
🚨 ALERTA CRÍTICA - RESTAURANTE 🚨

{{ $json.body.data.summary }}

⚠️ ALERTAS CRÍTICAS:
{{ $json.body.data.alerts
  | filter(x => x.severity === 'critical')
  | map(a => `• ${a.itemName}: ${a.description}`)
  | join("\n")
}}

📦 RECOMENDACIONES TOP:
{{ $json.body.data.recommendations
  | slice(0, 3)
  | map(r => `• ${r.itemName}: Comprar ${r.recommendedQuantity} (${r.priority})`)
  | join("\n")
}}

📊 INSIGHTS:
{{ $json.body.data.insights
  | slice(0, 3)
  | join("\n")
}}

🕐 Timestamp: {{ $now.format("YYYY-MM-DD HH:mm:ss") }}
```

---

### PASO 6: Email Notification (Opcional)

1. Buscar nodo "Send Email"
2. Configurar con Gmail/Outlook
3. Subject:

```
Análisis Operativo - {{ $now.format("YYYY-MM-DD") }}
```

4. Body: HTML con tabla de datos

---

### PASO 7: Save/Set Output

1. Agregar nodo "Set"
2. Mapear respuesta para guardar en BD

---

## 📊 Workflow Completo Recomendado

```
                    START
                      │
                      ▼
                ┌──────────────┐
                │ CRON TRIGGER │
                │ Cada 1 hora  │
                └──────┬───────┘
                       │
                       ▼
        ┌──────────────────────────┐
        │   HTTP REQUEST           │
        │ /api/analyze             │
        │ POST con inventario      │
        └──────┬─────────────┬─────┘
               │ success     │ error
               │             │
               ▼             ▼
        ┌──────────┐   ┌─────────┐
        │ IF node  │   │ Telegram│
        │ Críticos?│   │ (ERROR) │
        └────┬─────┘   └─────────┘
        ┌────┴────┐
        │ SÍ      │ NO
        ▼         ▼
    ┌────────┐  ┌──────┐
    │Telegram│  │Email │
    │& Slack │  │(LOG) │
    └────────┘  └──────┘
        │         │
        └────┬────┘
             │
             ▼
        ┌─────────┐
        │Database │ (futuro)
        │ Logger  │
        └─────────┘
             │
             ▼
           END
```

---

## 🧪 Probar el Workflow

### Test 1: Sin Datos

1. Click en "Test"
2. Verificar que llega la solicitud a Node.js

### Test 2: Con Alertas

1. Modificar datos de ejemplo para generar alertas
2. Verificar que Telegram recibe mensaje

### Test 3: Error Handling

1. Apagar servidor Node.js
2. Verificar que N8N notifica error

---

## 📱 Variables de Entorno N8N

Crear archivo `.env` en carpeta N8N:

```bash
# N8N Config
N8N_BASIC_AUTH_ACTIVE=true
N8N_BASIC_AUTH_USER=admin
N8N_BASIC_AUTH_PASSWORD=secure_password

# URLs
WEBHOOK_URL=http://localhost:5678/

# Integraciones
TELEGRAM_BOT_TOKEN=xxxxx
TELEGRAM_CHAT_ID=xxxxx

# Node.js Backend
NODEJS_BACKEND_URL=http://localhost:3000
```

---

## 🔒 Seguridad

### Para Producción:

1. **Usar HTTPS** - Implementar certificado SSL
2. **Autenticación** - N8N requiere login
3. **Rate Limiting** - Limitar requests desde N8N
4. **API Keys** - Usar en lugar de credenciales embed

```json
{
  "apiKey": "sk-restaurant-xxx",
  "timestamp": "2024-01-15T14:30:00Z",
  "signature": "hash_para_verificar_integridad"
}
```

---

## 🐛 Debugging N8N

### Ver Logs

```bash
docker-compose logs -f n8n
```

### Modo Debug en Workflow

1. Click en "Debug" en la barra superior
2. Ejecutar workflow
3. Ver entrada/salida de cada nodo

### Probar HTTP Request manualmente

```bash
# Copiar cURL desde N8N
curl -X POST http://localhost:3000/api/analyze \
  -H 'Content-Type: application/json' \
  -d '{"inventory":{...}, "sales":{...}}'
```

---

## 📚 Recursos

- **Docs N8N**: https://docs.n8n.io
- **Nodes del Community**: https://www.npmjs.com/search?q=n8n-nodes-base
- **Telegram Bot API**: https://core.telegram.org/bots/api
- **Ejemplos Workflows**: https://n8n.io/workflows

---

**¡N8N configurado! Ahora tu automatización está lista.** 🚀
