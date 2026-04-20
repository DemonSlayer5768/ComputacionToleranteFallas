/**
 * Controlador Principal: Endpoints HTTP
 * Recibe llamadas de N8N y expone el análisis
 */

import { Request, Response } from "express";
import { AnalyzeRequest, AnalyzeResponse } from "../interfaces/types";
import { validateInventoryData, validateSalesData } from "../utils/helpers";
import AnalysisService from "../services/AnalysisService";
import logger from "../utils/logger";

export class AnalysisController {
  /**
   * Endpoint: POST /analyze
   * Recibe datos de inventario y ventas
   * Retorna análisis completo
   */
  async analyze(req: Request, res: Response): Promise<void> {
    const startTime = Date.now();

    try {
      logger.info("Solicitud POST /analyze recibida");

      // PASO 1: Validar request
      const { inventory, sales, useLLM = false } = req.body as AnalyzeRequest;

      if (!inventory || !sales) {
        logger.warn("Datos incompletos en request");
        res.status(400).json({
          success: false,
          error: "Faltan datos: inventory y sales son requeridos",
        });
        return;
      }

      if (!validateInventoryData(inventory)) {
        logger.warn("Datos de inventario inválidos");
        res.status(400).json({
          success: false,
          error: "Formato de inventario inválido",
        });
        return;
      }

      if (!validateSalesData(sales)) {
        logger.warn("Datos de ventas inválidos");
        res.status(400).json({
          success: false,
          error: "Formato de ventas inválido",
        });
        return;
      }

      // PASO 2: Ejecutar análisis
      const analysisResult = await AnalysisService.performCompleteAnalysis(
        inventory,
        sales,
      );

      // PASO 3: Preparar response
      const response: AnalyzeResponse = {
        success: true,
        data: analysisResult,
        timestamp: new Date(),
      };

      // PASO 4: Opcional - Llamar a LLM
      if (useLLM) {
        logger.info("Generando insights con LLM...");
        const llmAnalysis = await AnalysisService.callLLM(
          analysisResult,
          "Proporciona insights operativos detallados basados en estos datos",
        );

        response.llmInsights = {
          analysis: llmAnalysis,
          recommendations: analysisResult.insights,
        };
      }

      // PASO 5: Enviar respuesta
      logger.info(`Análisis completado en ${Date.now() - startTime}ms`);
      res.status(200).json(response);
    } catch (error) {
      logger.error(`Error en /analyze: ${error}`);
      res.status(500).json({
        success: false,
        error: String(error),
        timestamp: new Date(),
      });
    }
  }

  /**
   * Endpoint: GET /health
   * Health check para N8N
   */
  health(req: Request, res: Response): void {
    res.status(200).json({
      status: "ok",
      timestamp: new Date(),
      uptime: process.uptime(),
    });
  }

  /**
   * Endpoint: GET /version
   * Retorna versión del servidor
   */
  version(req: Request, res: Response): void {
    res.status(200).json({
      version: "1.0.0",
      service: "restaurant-ai-assistant",
      mcp_tools: ["analizarInventario", "detectarAnomalias", "sugerirRestock"],
      timestamp: new Date(),
    });
  }

  /**
   * Endpoint: POST /webhook
   * Recibe webhooks desde N8N
   */
  async webhook(req: Request, res: Response): Promise<void> {
    try {
      logger.info("Webhook recibido desde N8N");

      const payload = req.body;

      // En una implementación real, aquí procesarías eventos específicos de N8N
      const response = {
        success: true,
        webhook_id: payload.webhook_id || "unknown",
        processed_at: new Date(),
        message: "Webhook recibido correctamente",
      };

      res.status(200).json(response);
    } catch (error) {
      logger.error(`Error en webhook: ${error}`);
      res.status(500).json({
        success: false,
        error: String(error),
      });
    }
  }
}

export default new AnalysisController();
