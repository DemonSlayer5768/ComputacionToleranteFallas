/**
 * Herramienta MCP 1: Analizar Inventario
 * Procesa datos de inventario y extrae insights básicos
 */

import {
  InventoryData,
  MCPToolResponse,
  ConsumptionPattern,
} from "../interfaces/types";
import logger from "../utils/logger";
import { calculatePercentageDifference, detectTrend } from "../utils/helpers";

export async function analizarInventario(
  data: InventoryData,
): Promise<MCPToolResponse> {
  const startTime = Date.now();
  logger.info("MCP Tool: analizarInventario iniciado");

  try {
    const patterns: ConsumptionPattern[] = [];

    // Simular análisis de patrones de cada item
    for (const item of data.items) {
      // Simulamos datos históricos de consumo diario
      // En producción, estos vendrían de una BD
      const historicalConsumption = [
        Math.random() * 5 + 10, // Simulamos 30 días
        Math.random() * 5 + 10,
        Math.random() * 5 + 10,
        Math.random() * 5 + 10,
        Math.random() * 5 + 10,
        Math.random() * 5 + 10,
        Math.random() * 5 + 10,
        Math.random() * 5 + 10,
      ];

      const avgDaily =
        historicalConsumption.reduce((a, b) => a + b, 0) /
        historicalConsumption.length;
      const trend = detectTrend(historicalConsumption);
      const daysSupply = item.currentStock / avgDaily;

      patterns.push({
        itemId: item.id,
        itemName: item.name,
        avgDaily: Math.round(avgDaily * 100) / 100,
        trend,
        daysSupply: Math.round(daysSupply),
      });
    }

    // Estadísticas generales
    const stats = {
      totalItems: data.items.length,
      averageStockLevel:
        Math.round(
          (data.items.reduce(
            (a, i) => a + (i.currentStock / i.maxStock) * 100,
            0,
          ) /
            data.items.length) *
            100,
        ) / 100,
      totalValue: data.total_value,
      itemsLowStock: data.items.filter((i) => i.currentStock < i.minStock)
        .length,
      itemsOptimalStock: data.items.filter(
        (i) => i.currentStock >= i.minStock && i.currentStock <= i.maxStock,
      ).length,
      itemsOverstock: data.items.filter((i) => i.currentStock > i.maxStock)
        .length,
    };

    logger.info(`Inventario analizado: ${stats.totalItems} items`);

    return {
      success: true,
      tool: "analizarInventario",
      data: {
        patterns,
        statistics: stats,
        timestamp: new Date(),
      },
      timestamp: new Date(),
      executionTime: Date.now() - startTime,
    };
  } catch (error) {
    logger.error(`Error en analizarInventario: ${error}`);
    return {
      success: false,
      tool: "analizarInventario",
      data: { error: String(error) },
      timestamp: new Date(),
      executionTime: Date.now() - startTime,
    };
  }
}
