/**
 * Herramienta MCP 3: Sugerir Restock
 * Genera recomendaciones de compra basadas en inventario y consumo
 */

import {
  InventoryData,
  SalesData,
  RestockSuggestion,
  MCPToolResponse,
} from "../interfaces/types";
import logger from "../utils/logger";
import { calculateDaysSupply } from "../utils/helpers";

export async function sugerirRestock(
  inventoryData: InventoryData,
  salesData: SalesData,
): Promise<MCPToolResponse> {
  const startTime = Date.now();
  logger.info("MCP Tool: sugerirRestock iniciado");

  try {
    const suggestions: RestockSuggestion[] = [];

    // Calcular consumo promedio por item
    const salesByItem = new Map<string, { quantity: number; price: number }>();
    for (const record of salesData.records) {
      const current = salesByItem.get(record.itemId) || {
        quantity: 0,
        price: 0,
      };
      current.quantity += record.quantity;
      current.price = Math.max(current.price, record.price);
      salesByItem.set(record.itemId, current);
    }

    // Generar sugerencias
    for (const item of inventoryData.items) {
      const sales = salesByItem.get(item.id);
      const avgDaily = sales ? sales.quantity / 1 : 0; // Simulamos período de 1 día

      // Calcular días de suministro
      const daysSupply = calculateDaysSupply(item.currentStock, avgDaily);

      // CRITERIO 1: Stock debajo del mínimo
      if (item.currentStock < item.minStock) {
        const needToReach = item.maxStock - item.currentStock;
        suggestions.push({
          itemId: item.id,
          itemName: item.name,
          currentStock: item.currentStock,
          recommendedQuantity: needToReach,
          estimatedCost: needToReach * item.unitCost,
          reason: `Stock crítico: solo quedan ${item.currentStock}/${item.minStock} ${item.unit}`,
          priority: "high",
        });
      }
      // CRITERIO 2: Menos de 3 días de suministro
      else if (daysSupply < 3 && daysSupply > 0) {
        const needToReach = item.maxStock - item.currentStock;
        suggestions.push({
          itemId: item.id,
          itemName: item.name,
          currentStock: item.currentStock,
          recommendedQuantity: needToReach,
          estimatedCost: needToReach * item.unitCost,
          reason: `Suministro bajo: solo ${daysSupply} días de existencia`,
          priority: "high",
        });
      }
      // CRITERIO 3: 3-7 días (reabastecimiento mediano)
      else if (daysSupply >= 3 && daysSupply < 7) {
        const needToReach = Math.round(
          (item.maxStock - item.currentStock) * 0.7,
        );
        suggestions.push({
          itemId: item.id,
          itemName: item.name,
          currentStock: item.currentStock,
          recommendedQuantity: needToReach,
          estimatedCost: needToReach * item.unitCost,
          reason: `Reabastecimiento programado: ${daysSupply} días estimados`,
          priority: "medium",
        });
      }
      // CRITERIO 4: Consumo alto detected (prevención)
      else if (
        avgDaily > item.maxStock * 0.25 &&
        item.currentStock < item.maxStock * 0.8
      ) {
        const needToReach = Math.round(
          (item.maxStock - item.currentStock) * 0.5,
        );
        suggestions.push({
          itemId: item.id,
          itemName: item.name,
          currentStock: item.currentStock,
          recommendedQuantity: needToReach,
          estimatedCost: needToReach * item.unitCost,
          reason: `Alto consumo detectado: ${Math.round(avgDaily)} unidades/día`,
          priority: "medium",
        });
      }
    }

    // Ordenar por prioridad
    suggestions.sort((a, b) => {
      const priorityOrder = { high: 0, medium: 1, low: 2 };
      return priorityOrder[a.priority] - priorityOrder[b.priority];
    });

    // Calcular costo total
    const totalCost = suggestions.reduce((sum, s) => sum + s.estimatedCost, 0);

    logger.info(
      `Se generaron ${suggestions.length} sugerencias de reabastecimiento`,
    );

    return {
      success: true,
      tool: "sugerirRestock",
      data: {
        suggestions,
        summary: {
          totalSuggestions: suggestions.length,
          highPriority: suggestions.filter((s) => s.priority === "high").length,
          mediumPriority: suggestions.filter((s) => s.priority === "medium")
            .length,
          estimatedTotalCost: totalCost,
        },
      },
      timestamp: new Date(),
      executionTime: Date.now() - startTime,
    };
  } catch (error) {
    logger.error(`Error en sugerirRestock: ${error}`);
    return {
      success: false,
      tool: "sugerirRestock",
      data: { error: String(error) },
      timestamp: new Date(),
      executionTime: Date.now() - startTime,
    };
  }
}
