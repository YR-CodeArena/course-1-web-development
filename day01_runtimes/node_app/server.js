const http = require('node:http');

const server = http.createServer((req, res) => {
  const url = new URL(req.url, `http://${req.headers.host}`);
  const path = url.pathname;

  res.setHeader('Content-Type', 'application/json');

  if (path === '/health') {
    res.writeHead(200);
    res.end(JSON.stringify({ ok: true }));
    return;
  }

  if (path === '/delay') {
    setTimeout(() => {
      res.writeHead(200);
      res.end(
        JSON.stringify({
          ok: true,
          runtime: 'node',
          delayed_seconds: 1.5,
        })
      );
    }, 1500);
    return;
  }

  res.writeHead(404);
  res.end(JSON.stringify({ error: 'Not Found' }));
});

const PORT = 8003;
server.listen(PORT, 'localhost', () => {
  console.log(`Node server running at http://localhost:${PORT}`);
});
