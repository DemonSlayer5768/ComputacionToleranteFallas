/**
 * Servicio Principal: Orquestación de herramientas MCP
 * Este servicio coordina las 3 herramientas MCP
 */

import {
  InventoryData,
  SalesData,
  AnalysisResult,
  Anomaly,
  RestockSuggestion,
  ConsumptionPattern,
} from "../interfaces/types";
import { analizarInventario } from "../tools/analizarInventario";
import { detectarAnomalias } from "../tools/detectarAnomalias";
import { sugerirRestock } from "../tools/sugerirRestock";
import logger from "../utils/logger";
import { generateSummary, sortAnomaliesBySeverity } from "../utils/helpers";

export class AnalysisService {
  /**
   * Ejecuta análisis completo usando las 3 herramientas MCP
   */
  async performCompleteAnalysis(
    inventory: InventoryData,
    sales: SalesData,
  ): Promise<AnalysisResult> {
    logger.info("Iniciando análisis completo del sistema...");

    try {
      // PASO 1: Ejecutar las 3 herramientas MCP en paralelo para mejor performance
      const [inventoryResponse, anomaliesResponse, restockResponse] =
        await Promise.all([
          analizarInventario(inventory),
          detectarAnomalias(inventory, sales),
          sugerirRestock(inventory, sales),
        ]);

      // PASO 2: Validar respuestas
      if (!inventoryResponse.success) {
        logger.error("Fallo en analizarInventario");
        throw new Error("Fallo en análisis de inventario");
      }
      if (!anomaliesResponse.success) {
        logger.error("Fallo en detectarAnomalias");
        throw new Error("Fallo en detección de anomalías");
      }
      if (!restockResponse.success) {
        logger.error("Fallo en sugerirRestock");
        throw new Error("Fallo en sugerencias de reabastecimiento");
      }

      // PASO 3: Compilar resultados
      const alerts: Anomaly[] = anomaliesResponse.data.anomalies || [];
      const recommendations: RestockSuggestion[] =
        restockResponse.data.suggestions || [];
      const patterns: ConsumptionPattern[] =
        inventoryResponse.data.patterns || [];

      // PASO 4: Generar resumen y insights
      const summary = generateSummary(alerts, recommendations, patterns);
      const insights = this.generateInsights(
        alerts,
        recommendations,
        patterns,
        inventory,
      );

      const result: AnalysisResult = {
        alerts: sortAnomaliesBySeverity(alerts),
        recommendations,
        patterns,
        summary,
        insights,
      };

      logger.info("Análisis completado exitosamente");
      logger.debug(`Resultado: ${JSON.stringify(result, null, 2)}`);

      return result;
    } catch (error) {
      logger.error(`Error en análisis completo: ${error}`);
      throw error;
    }
  }

  /**
   * Genera insights inteligentes basados en datos
   */
  private generateInsights(
    alerts: Anomaly[],
    suggestions: RestockSuggestion[],
    patterns: ConsumptionPattern[],
    inventory: InventoryData,
  ): string[] {
    const insights: string[] = [];

    // INSIGHT 1: Mermas detectadas
    const mermas = alerts.filter((a) => a.type === "merma");
    if (mermas.length > 0) {
      const totalMerma = mermas.reduce((sum, m) => sum + (m.value || 0), 0);
      insights.push(
        `⚠️ MERMA CRÍTICA: Se detectó pérdida de ${Math.round(totalMerma)} unidades en ${mermas.length} producto(s)`,
      );
    }

    // INSIGHT 2: Items con bajo stock
    const lowStock = alerts.filter((a) => a.type === "bajo_stock");
    if (lowStock.length > 0) {
      insights.push(
        `📉 STOCK CRÍTICO: ${lowStock.length} producto(s) por debajo del mínimo - acción inmediata`,
      );
    }

    // INSIGHT 3: Tendencias de consumo
    const increasingTrend = patterns.filter((p) => p.trend === "increasing");
    if (increasingTrend.length > 0) {
      insights.push(
        `📈 TENDENCIA ALCISTA: ${increasingTrend.length} producto(s) con consumo en aumento`,
      );
    }

    // INSIGHT 4: Costo de reabastecimiento
    const totalCost = suggestions.reduce((sum, s) => sum + s.estimatedCost, 0);
    if (totalCost > 0) {
      insights.push(
        `💰 INVERSIÓN SUGERIDA: $${totalCost.toFixed(2)} para reabastecimiento`,
      );
    }

    // INSIGHT 5: Items a punto de agotarse
    const criticalDays = patterns.filter((p) => p.daysSupply <= 2);
    if (criticalDays.length > 0) {
      insights.push(
        `🚨 URGENCIA: ${criticalDays.map((p) => p.itemName).join(", ")} se agotan en ≤2 días`,
      );
    }

    // INSIGHT 6: Salud general del inventario
    const healthPercentage =
      ((inventory.items.length - lowStock.length) / inventory.items.length) *
      100;
    if (healthPercentage >= 80) {
      insights.push(
        "✅ Salud del inventario: EXCELENTE (80%+ en niveles óptimos)",
      );
    } else if (healthPercentage >= 50) {
      insights.push("⚠️ Salud del inventario: REGULAR (requer supervisión)");
    } else {
      insights.push("🔴 Salud del inventario: CRÍTICA (acción urgente)");
    }

    return insights;
  }

  /**
   * Simula llamada a LLM (OpenAI/Anthropic)
   * TODO: Implementar integración real
   */
  async callLLM(analysis: AnalysisResult, prompt: string): Promise<string> {
    logger.info("Llamando a LLM con análisis...");

    // Por ahora, retornamos un análisis simulado
    // En producción, aquí irían las llamadas a OpenAI o Anthropic
    return `
Análisis Generado por LLM:

${analysis.summary}

### Alertas Prioritarias:
${analysis.alerts
  .slice(0, 3)
  .map((a) => `- [${a.severity.toUpperCase()}] ${a.itemName}: ${a.description}`)
  .join("\n")}

### Recomendaciones:
${analysis.recommendations
  .slice(0, 3)
  .map(
    (r) =>
      `- ${r.itemName}: Comprar ${r.recommendedQuantity} unidades ($${r.estimatedCost.toFixed(2)})`,
  )
  .join("\n")}

### Próximos Pasos:
1. Verificar mermas reportadas
2. Procesar compras urgentes
3. Revisar tendencias de consumo
    `.trim();
  }
}

export default new AnalysisService();
