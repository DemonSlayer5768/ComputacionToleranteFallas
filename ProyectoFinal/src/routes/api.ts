/**
 * Rutas del servidor
 */

import { Router } from "express";
import AnalysisController from "../controllers/AnalysisController";

const router = Router();

/**
 * POST /analyze
 * Endpoint principal para análisis de inventario
 * Request: { inventory: InventoryData, sales: SalesData, useLLM?: boolean }
 * Response: AnalyzeResponse
 */
router.post("/analyze", (req, res) => AnalysisController.analyze(req, res));

/**
 * GET /health
 * Health check
 */
router.get("/health", (req, res) => AnalysisController.health(req, res));

/**
 * GET /version
 * Información de versión
 */
router.get("/version", (req, res) => AnalysisController.version(req, res));

/**
 * POST /webhook
 * Recibe webhooks desde N8N
 */
router.post("/webhook", (req, res) => AnalysisController.webhook(req, res));

export default router;
