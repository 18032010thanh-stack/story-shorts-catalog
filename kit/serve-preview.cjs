/* Serve one preview folder with byte ranges for browser seeking. */
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');

const root = fs.realpathSync(process.argv[2] || 'delivery');
const port = Number(process.argv[3] || 3000);
const host = process.argv[4] || '127.0.0.1';
const types = {
  '.mp4': 'video/mp4',
  '.srt': 'text/plain; charset=utf-8',
  '.html': 'text/html; charset=utf-8',
};

http.createServer((req, res) => {
  if (!['GET', 'HEAD'].includes(req.method)) {
    return res.writeHead(405, { Allow: 'GET, HEAD' }).end();
  }
  let name;
  let stat;
  try {
    const pathname = decodeURIComponent(new URL(req.url, 'http://localhost').pathname);
    name = fs.realpathSync(path.join(root, pathname === '/' ? '/index.html' : pathname));
    stat = fs.statSync(name);
  } catch {
    return res.writeHead(404).end();
  }
  const type = types[path.extname(name)];
  if (!name.startsWith(root + path.sep) || !stat.isFile() || !type || !stat.size) {
    return res.writeHead(404).end();
  }

  const size = stat.size;
  let start = 0;
  let end = size - 1;
  const headers = { 'Content-Type': type, 'Accept-Ranges': 'bytes', 'Cache-Control': 'no-cache' };
  if (req.headers.range) {
    const range = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range);
    if (range && (range[1] || Number(range[2]) > 0)) {
      start = range[1] ? Number(range[1]) : Math.max(0, size - Number(range[2]));
      end = range[1] && range[2] ? Math.min(end, Number(range[2])) : end;
    } else {
      start = size;
    }
    if (start > end) return res.writeHead(416, { 'Content-Range': 'bytes */' + size }).end();
    headers['Content-Range'] = `bytes ${start}-${end}/${size}`;
  }
  headers['Content-Length'] = end - start + 1;
  res.writeHead(headers['Content-Range'] ? 206 : 200, headers);
  if (req.method === 'HEAD') return res.end();
  const stream = fs.createReadStream(name, { start, end });
  stream.on('error', error => res.destroy(error));
  res.on('close', () => stream.destroy());
  stream.pipe(res);
}).listen(port, host);
