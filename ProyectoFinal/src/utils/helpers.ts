/**
 * Utilidades y helpers
 */
import {
  Anomaly,
  RestockSuggestion,
  ConsumptionPattern,
} from "../interfaces/types";

/**
 * Calcula el porcentaje de diferencia entre valores
 */
export function calculatePercentageDifference(
  actual: number,
  expected: number,
): number {
  if (expected === 0) return 0;
  return ((actual - expected) / expected) * 100;
}

/**
 * Formatea moneda
 */
export function formatCurrency(
  amount: number,
  currency: string = "MXN",
): string {
  return new Intl.NumberFormat("es-MX", {
    style: "currency",
    currency,
  }).format(amount);
}

/**
 * Crea una alerta de anomalía
 */
export function createAnomaly(
  type: Anomaly["type"],
  severity: Anomaly["severity"],
  itemName: string,
  itemId: string,
  description: string,
  value?: number,
  percentage?: number,
): Anomaly {
  return {
    type,
    severity,
    itemId,
    itemName,
    description,
    value,
    percentage,
  };
}

/**
 * Calcula días de suministro restante
 */
export function calculateDaysSupply(
  currentStock: number,
  avgDaily: number,
): number {
  if (avgDaily === 0) return 0;
  return Math.round(currentStock / avgDaily);
}

/**
 * Detecta tendencia de consumo
 */
export function detectTrend(
  values: number[],
): "increasing" | "stable" | "decreasing" {
  if (values.length < 2) return "stable";

  const avgFirst =
    values.slice(0, Math.floor(values.length / 2)).reduce((a, b) => a + b, 0) /
    Math.floor(values.length / 2);
  const avgSecond =
    values.slice(Math.floor(values.length / 2)).reduce((a, b) => a + b, 0) /
    Math.ceil(values.length / 2);

  const change = ((avgSecond - avgFirst) / avgFirst) * 100;

  if (change > 10) return "increasing";
  if (change < -10) return "decreasing";
  return "stable";
}

/**
 * Ordena anomalías por severidad
 */
export function sortAnomaliesBySeverity(anomalies: Anomaly[]): Anomaly[] {
  const severityOrder = { critical: 0, warning: 1, info: 2 };
  return [...anomalies].sort(
    (a, b) => severityOrder[a.severity] - severityOrder[b.severity],
  );
}

/**
 * Genera resumen ejecutivo
 */
export function generateSummary(
  anomalies: Anomaly[],
  suggestions: RestockSuggestion[],
  patterns: ConsumptionPattern[],
): string {
  const criticalCount = anomalies.filter(
    (a) => a.severity === "critical",
  ).length;
  const warningCount = anomalies.filter((a) => a.severity === "warning").length;
  const highPriorityRestock = suggestions.filter(
    (s) => s.priority === "high",
  ).length;

  return `
Resumen Operativo:
- Alertas Críticas: ${criticalCount}
- Advertencias: ${warningCount}
- Items para reabastecer (alta prioridad): ${highPriorityRestock}
- Patrones de consumo detectados: ${patterns.length}
  `.trim();
}

/**
 * Valida datos de entrada
 */
export function validateInventoryData(data: any): boolean {
  if (!data || typeof data !== "object") return false;
  if (!Array.isArray(data.items)) return false;
  // Acepta timestamp como string (ISO) u objeto Date
  if (
    !data.timestamp ||
    (typeof data.timestamp !== "string" && typeof data.timestamp !== "object")
  )
    return false;
  if (data.items.length === 0) return false;
  return true;
}

/**
 * Valida datos de ventas
 */
export function validateSalesData(data: any): boolean {
  if (!data || typeof data !== "object") return false;
  if (!Array.isArray(data.records)) return false;
  // Acepta timestamp como string (ISO) u objeto Date
  if (
    !data.timestamp ||
    (typeof data.timestamp !== "string" && typeof data.timestamp !== "object")
  )
    return false;
  if (data.records.length === 0) return false;
  return true;
}
