/**
 * Herramienta MCP 2: Detectar Anomalías
 * Identifica mermas, discrepancias y patrones anormales
 */

import {
  InventoryData,
  SalesData,
  Anomaly,
  MCPToolResponse,
} from "../interfaces/types";
import logger from "../utils/logger";
import {
  calculatePercentageDifference,
  createAnomaly,
  sortAnomaliesBySeverity,
} from "../utils/helpers";

export async function detectarAnomalias(
  inventoryData: InventoryData,
  salesData: SalesData,
): Promise<MCPToolResponse> {
  const startTime = Date.now();
  logger.info("MCP Tool: detectarAnomalias iniciado");

  try {
    const anomalies: Anomaly[] = [];

    // ANOMALÍA 1: Items con bajo stock
    for (const item of inventoryData.items) {
      if (item.currentStock < item.minStock) {
        const percentage = calculatePercentageDifference(
          item.currentStock,
          item.minStock,
        );
        anomalies.push(
          createAnomaly(
            "bajo_stock",
            percentage < -50 ? "critical" : "warning",
            item.name,
            item.id,
            `Stock por debajo del mínimo: ${item.currentStock}/${item.minStock} ${item.unit}`,
            item.currentStock - item.minStock,
            percentage,
          ),
        );
      }
    }

    // ANOMALÍA 2: Detectar posibles MERMAS
    // Comparamos ventas vs salida de inventario esperada
    const salesByItem = new Map<string, number>();
    for (const record of salesData.records) {
      salesByItem.set(
        record.itemId,
        (salesByItem.get(record.itemId) || 0) + record.quantity,
      );
    }

    for (const item of inventoryData.items) {
      const registeredSales = salesByItem.get(item.id) || 0;

      // Si hay venta registrada pero no proporcional a stock, posible merma
      if (registeredSales > 0 && item.currentStock < item.minStock * 0.5) {
        const expectedRemaining = item.maxStock - registeredSales;
        const discrepancy = expectedRemaining - item.currentStock;

        if (discrepancy > item.maxStock * 0.1) {
          // Si la discrepancia es > 10%
          anomalies.push(
            createAnomaly(
              "merma",
              "critical",
              item.name,
              item.id,
              `Posible merma detectada: pérdida estimada de ${Math.round(discrepancy)} ${item.unit}`,
              discrepancy,
              (discrepancy / expectedRemaining) * 100,
            ),
          );
        }
      }
    }

    // ANOMALÍA 3: Sobrestock
    for (const item of inventoryData.items) {
      if (item.currentStock > item.maxStock) {
        const excess = item.currentStock - item.maxStock;
        anomalies.push(
          createAnomaly(
            "alto_consumo",
            "info",
            item.name,
            item.id,
            `Stock excesivo: ${item.currentStock}/${item.maxStock} ${item.unit}`,
            excess,
            (excess / item.maxStock) * 100,
          ),
        );
      }
    }

    // ANOMALÍA 4: Alto consumo (tendencia peligrosa)
    // Si las ventas de hoy superan el promedio histórico
    const avgDailySales =
      salesData.records.length > 0
        ? salesData.totalItems / 1 // Simulamos 1 día
        : 0;

    for (const item of inventoryData.items) {
      const itemSales = salesByItem.get(item.id) || 0;
      if (itemSales > item.maxStock * 0.3) {
        // Si vende >30% del max en un día
        anomalies.push(
          createAnomaly(
            "alto_consumo",
            "warning",
            item.name,
            item.id,
            `Consumo inusualmente alto: ${itemSales} unidades vendidas`,
            itemSales,
            (itemSales / item.maxStock) * 100,
          ),
        );
      }
    }

    const sorted = sortAnomaliesBySeverity(anomalies);

    logger.info(`Se detectaron ${anomalies.length} anomalías`);

    return {
      success: true,
      tool: "detectarAnomalias",
      data: {
        anomalies: sorted,
        count: anomalies.length,
        critical: anomalies.filter((a) => a.severity === "critical").length,
        warnings: anomalies.filter((a) => a.severity === "warning").length,
      },
      timestamp: new Date(),
      executionTime: Date.now() - startTime,
    };
  } catch (error) {
    logger.error(`Error en detectarAnomalias: ${error}`);
    return {
      success: false,
      tool: "detectarAnomalias",
      data: { error: String(error) },
      timestamp: new Date(),
      executionTime: Date.now() - startTime,
    };
  }
}
