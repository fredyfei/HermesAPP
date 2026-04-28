const express = require('express');
const os = require('os');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;
const HOST = process.env.HOST || '0.0.0.0';

// Middleware
app.use(express.json());
app.use(express.static(path.join(__dirname, 'public')));

// Request logging
app.use((req, res, next) => {
  const now = new Date().toISOString();
  console.log(`[${now}] ${req.method} ${req.url} - ${req.ip}`);
  next();
});

// Health check / API root
app.get('/api', (req, res) => {
  res.json({
    status: 'ok',
    message: 'Hermes Web Server is running!',
    timestamp: new Date().toISOString(),
    uptime: process.uptime(),
    version: require('./package.json').version
  });
});

// Server info endpoint
app.get('/api/info', (req, res) => {
  const networkInterfaces = os.networkInterfaces();
  const addresses = [];
  
  for (const [iface, addrs] of Object.entries(networkInterfaces)) {
    for (const addr of addrs) {
      if (addr.family === 'IPv4' && !addr.internal) {
        addresses.push({ interface: iface, address: addr.address });
      }
    }
  }

  res.json({
    hostname: os.hostname(),
    platform: os.platform(),
    arch: os.arch(),
    nodeVersion: process.version,
    localIPs: addresses,
    listenAddress: `${HOST}:${PORT}`
  });
});

// Echo endpoint for testing
app.post('/api/echo', (req, res) => {
  res.json({
    received: req.body,
    timestamp: new Date().toISOString()
  });
});

// Catch-all -> serve index.html
app.get('*', (req, res) => {
  res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Error handler
app.use((err, req, res, next) => {
  console.error(err.stack);
  res.status(500).json({ error: 'Internal Server Error' });
});

app.listen(PORT, HOST, () => {
  console.log(`======================================`);
  console.log(`  🚀 Hermes Web Server Started`);
  console.log(`======================================`);
  console.log(`  Listening on: http://${HOST}:${PORT}`);
  console.log(`  Public access: http://0.0.0.0:${PORT}`);
  console.log(`======================================`);
  
  const networkInterfaces = os.networkInterfaces();
  console.log('  Available on your network:');
  for (const [iface, addrs] of Object.entries(networkInterfaces)) {
    for (const addr of addrs) {
      if (addr.family === 'IPv4' && !addr.internal) {
        console.log(`    http://${addr.address}:${PORT}  (${iface})`);
      }
    }
  }
  console.log(`======================================`);
});
