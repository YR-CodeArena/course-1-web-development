const http = require('node:http');

const PRODUCTS = [
  { id: 1, name: 'Clean Code', category: 'books', price: 35.0 },
  { id: 2, name: 'Designing Data-Intensive Applications', category: 'books', price: 45.0 },
  { id: 3, name: 'Mechanical Keyboard', category: 'electronics', price: 120.0 },
  { id: 4, name: 'USB-C Hub', category: 'electronics', price: 40.0 },
  { id: 5, name: 'The Pragmatic Programmer', category: 'books', price: 42.0 },
];

function sendJson(res, status, payload) {
  res.writeHead(status, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify(payload));
}

const server = http.createServer((req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  const path = url.pathname;

  if (req.method === 'GET' && path === '/products') {
    const category = url.searchParams.get('category');
    let results = PRODUCTS;

    if (category) {
      results = PRODUCTS.filter(
        (item) => item.category.toLowerCase() === category.toLowerCase()
      );
    }

    sendJson(res, 200, { success: true, count: results.length, data: results });
    return;
  }

  if (req.method === 'POST' && path === '/products') {
    // 1. Verify Content-Type header
    const contentType = req.headers['content-type'] || '';
    if (!contentType.toLowerCase().includes('application/json')) {
      sendJson(res, 400, { success: false, error: 'Content-Type must be application/json' });
      return;
    }

    const chunks = [];
    req.on('data', (chunk) => chunks.push(chunk));

    req.on('end', () => {
      // 2. Safely parse JSON inside try/catch so SyntaxError never crashes Node
      let data;
      try {
        const rawBody = Buffer.concat(chunks).toString('utf8');
        data = JSON.parse(rawBody);
        if (!data || typeof data !== 'object' || Array.isArray(data)) {
          throw new Error('Invalid JSON object');
        }
      } catch {
        sendJson(res, 400, { success: false, error: 'Invalid JSON payload' });
        return;
      }

      // 3. Validate required fields
      if (typeof data.name !== 'string' || data.name.trim() === '') {
        sendJson(res, 400, { success: false, error: "Field 'name' is required" });
        return;
      }

      if (typeof data.price !== 'number' || Number.isNaN(data.price) || data.price <= 0) {
        sendJson(res, 400, { success: false, error: "Field 'price' must be a positive number" });
        return;
      }

      const newProduct = {
        id: PRODUCTS.length + 1,
        name: data.name.trim(),
        category: String(data.category || 'general').trim() || 'general',
        price: data.price,
      };
      PRODUCTS.push(newProduct);

      sendJson(res, 201, { success: true, data: newProduct });
    });
    return;
  }

  // Unified 404 JSON envelope
  sendJson(res, 404, { success: false, error: 'Not Found' });
});

server.listen(8003, 'localhost', () => {
  console.log('Node server running on http://localhost:8003');
});