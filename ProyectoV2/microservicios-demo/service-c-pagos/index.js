const express = require("express");
const redis = require("redis");
const axios = require("axios");
require("dotenv").config();

const app = express();
const PORT = process.env.PORT || 3000;

// Redis client - versión 4.x+
const redisClient = redis.createClient({
  host: process.env.REDIS_HOST || "localhost",
  port: process.env.REDIS_PORT || 6379,
  legacyMode: true,
});

redisClient.on("error", (err) => console.error("Redis error:", err));
redisClient.on("connect", () => console.log("Connected to Redis"));
redisClient.connect().catch(console.error);

app.use(express.json());

// Health check
app.get("/health", (req, res) => {
  res.json({ status: "healthy" });
});

// Readiness check
app.get("/ready", async (req, res) => {
  try {
    await redisClient.ping();
    res.json({ status: "ready" });
  } catch (error) {
    res.status(503).json({ status: "not ready", error: error.message });
  }
});

// List payments
app.get("/pagos", async (req, res) => {
  try {
    const pagos = await redisClient.lRange("pagos", 0, -1);
    res.json({ pagos: pagos || [], total: pagos ? pagos.length : 0 });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Create payment
app.post("/pagos", async (req, res) => {
  try {
    const pago = {
      id: Date.now(),
      monto: req.body.monto,
      estado: "pendiente",
      creado_en: new Date().toISOString(),
    };

    await redisClient.rPush("pagos", JSON.stringify(pago));
    res.status(201).json(pago);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Get payment
app.get("/pagos/:id", async (req, res) => {
  try {
    const pago = await redisClient.get(`pago:${req.params.id}`);
    if (!pago) {
      return res.status(404).json({ error: "Payment not found" });
    }
    res.json(JSON.parse(pago));
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Process payment
app.post("/pagos/:id/procesar", async (req, res) => {
  try {
    const pagoId = req.params.id;
    const pago = await redisClient.get(`pago:${pagoId}`);

    if (!pago) {
      return res.status(404).json({ error: "Payment not found" });
    }

    const pagoProcesado = {
      ...JSON.parse(pago),
      estado: "completado",
      procesado_en: new Date().toISOString(),
    };

    await redisClient.set(`pago:${pagoId}`, JSON.stringify(pagoProcesado));
    res.json(pagoProcesado);
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
});

// Start server
app.listen(PORT, () => {
  console.log(`Service C (Pagos) running on port ${PORT}`);
});

module.exports = app;
