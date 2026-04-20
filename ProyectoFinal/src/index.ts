/**
 * Servidor Express Principal
 * Punto de entrada de la aplicación
 */

import express, { Express, Request, Response, NextFunction } from "express";
import cors from "cors";
import helmet from "helmet";
import dotenv from "dotenv";
import logger from "./utils/logger";
import apiRoutes from "./routes/api";

// Cargar variables de entorno
dotenv.config();

const app: Express = express();
const PORT = process.env.PORT || 3000;
const NODE_ENV = process.env.NODE_ENV || "development";

// ============= MIDDLEWARE =============

// Seguridad
app.use(helmet());

// CORS
app.use(
  cors({
    origin:
      process.env.NODE_ENV === "production"
        ? ["http://localhost:5678"] // N8N en producción
        : "*", // Permitir todos en dev
    credentials: true,
  }),
);

// Body parsing
app.use(express.json({ limit: "50mb" }));
app.use(express.urlencoded({ limit: "50mb", extended: true }));

// ============= LOGGING MIDDLEWARE =============

app.use((req: Request, res: Response, next: NextFunction) => {
  const method = req.method;
  const path = req.path;
  const ip = req.ip;

  // Log de request
  logger.info(`${method} ${path} - IP: ${ip}`);

  // Medir tiempo de respuesta
  const start = Date.now();

  res.on("finish", () => {
    const duration = Date.now() - start;
    const statusCode = res.statusCode;
    logger.debug(`${method} ${path} - ${statusCode} (${duration}ms)`);
  });

  next();
});

// ============= ERROR HANDLING MIDDLEWARE =============

app.use((err: any, req: Request, res: Response, next: NextFunction) => {
  logger.error(`Error: ${err.message}`);

  res.status(err.status || 500).json({
    success: false,
    error: err.message || "Error interno del servidor",
    timestamp: new Date(),
  });
});

// ============= RUTAS =============

// Rutas API
app.use("/api", apiRoutes);

// Root endpoint
app.get("/", (req: Request, res: Response) => {
  res.json({
    service: "Restaurant AI Assistant - MCP Server",
    version: "1.0.0",
    environment: NODE_ENV,
    endpoints: {
      health: "GET /api/health",
      version: "GET /api/version",
      analyze: "POST /api/analyze",
      webhook: "POST /api/webhook",
    },
    mcp_tools: [
      {
        name: "analizarInventario",
        description: "Analiza datos de inventario y detecta patrones",
        input: { inventory: "InventoryData" },
      },
      {
        name: "detectarAnomalias",
        description: "Detecta mermas, bajo stock y anomalías",
        input: { inventory: "InventoryData", sales: "SalesData" },
      },
      {
        name: "sugerirRestock",
        description: "Genera recomendaciones de compra",
        input: { inventory: "InventoryData", sales: "SalesData" },
      },
    ],
    documentation: "Ver docs/ para más información",
  });
});

// ============= 404 HANDLER =============

app.use((req: Request, res: Response) => {
  logger.warn(`Ruta no encontrada: ${req.method} ${req.path}`);
  res.status(404).json({
    success: false,
    error: "Ruta no encontrada",
    path: req.path,
  });
});

// ============= INICIAR SERVIDOR =============

const server = app.listen(PORT, () => {
  logger.info(`
╔════════════════════════════════════════════════════════════════╗
║   🚀 RESTAURANT AI ASSISTANT - MCP SERVER INICIADO             ║
╠════════════════════════════════════════════════════════════════╣
║                                                                ║
║   Servidor: http://localhost:${PORT}                          
║   Entorno: ${NODE_ENV}                                        
║   OpenAI: ${process.env.OPENAI_API_KEY ? "✅ Configurado" : "❌ No configurado"}         
║   Anthropic: ${process.env.ANTHROPIC_API_KEY ? "✅ Configurado" : "❌ No configurado"}     
║                                                                ║
║   Herramientas MCP disponibles:                               ║
║   ✓ analizarInventario                                        ║
║   ✓ detectarAnomalias                                         ║
║   ✓ sugerirRestock                                            ║
║                                                                ║
║   Endpoints:                                                  ║
║   GET  /api/health      - Health check                        ║
║   GET  /api/version     - Versión del servidor                ║
║   POST /api/analyze     - Análisis completo                   ║
║   POST /api/webhook     - Webhook N8N                         ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝
  `);
});

// ============= MANEJO DE ERRORES NO CAPTURADOS =============

process.on("unhandledRejection", (reason: any) => {
  logger.error(`Promesa rechazada no manejada: ${reason}`);
});

process.on("uncaughtException", (error: any) => {
  logger.error(`Excepción no capturada: ${error}`);
  process.exit(1);
});

// ============= GRACEFUL SHUTDOWN =============

process.on("SIGTERM", () => {
  logger.info("SIGTERM recibido. Apagando servidor gracefully...");
  server.close(() => {
    logger.info("Servidor cerrado");
    process.exit(0);
  });
});

export default app;
