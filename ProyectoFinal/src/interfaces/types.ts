/**
 * Interfaces para tipos de datos del sistema
 */

// ============= INVENTARIO =============
export interface InventoryItem {
  id: string;
  name: string;
  category: "bebida" | "insumo" | "comida";
  currentStock: number;
  minStock: number;
  maxStock: number;
  unit: string;
  unitCost: number;
  lastUpdated: Date;
}

export interface InventoryData {
  timestamp: Date;
  items: InventoryItem[];
  total_value: number;
}

// ============= VENTAS =============
export interface SalesRecord {
  id: string;
  itemId: string;
  itemName: string;
  quantity: number;
  price: number;
  timestamp: Date;
  category: string;
}

export interface SalesData {
  timestamp: Date;
  records: SalesRecord[];
  totalSales: number;
  totalItems: number;
}

// ============= ANÁLISIS =============
export interface Anomaly {
  type: "merma" | "bajo_stock" | "alto_consumo" | "discrepancia";
  severity: "info" | "warning" | "critical";
  itemId: string;
  itemName: string;
  description: string;
  value?: number;
  percentage?: number;
}

export interface RestockSuggestion {
  itemId: string;
  itemName: string;
  currentStock: number;
  recommendedQuantity: number;
  estimatedCost: number;
  reason: string;
  priority: "low" | "medium" | "high";
}

export interface ConsumptionPattern {
  itemId: string;
  itemName: string;
  avgDaily: number;
  trend: "increasing" | "stable" | "decreasing";
  daysSupply: number;
}

// ============= RESPUESTAS MCP =============
export interface MCPToolResponse {
  success: boolean;
  tool: string;
  data: any;
  timestamp: Date;
  executionTime: number;
}

export interface AnalysisResult {
  alerts: Anomaly[];
  recommendations: RestockSuggestion[];
  patterns: ConsumptionPattern[];
  summary: string;
  insights: string[];
}

// ============= REQUEST/RESPONSE HTTP =============
export interface AnalyzeRequest {
  inventory: InventoryData;
  sales: SalesData;
  period: "daily" | "weekly";
  useLLM?: boolean;
}

export interface AnalyzeResponse {
  success: boolean;
  data: AnalysisResult;
  llmInsights?: {
    analysis: string;
    recommendations: string[];
  };
  timestamp: Date;
}

// ============= LOGGING =============
export interface LogEntry {
  level: "info" | "warn" | "error" | "debug";
  message: string;
  context?: Record<string, any>;
  timestamp: Date;
}
