# Access log report

A web server access log is available at `/app/access.log`. It is in Apache
"common log format" — one request per line. For example:

    192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Parse the log and write a summary report as a single JSON object to
`/app/report.json` containing exactly these three keys:

- `total_requests` (integer): the total number of requests (non-empty log lines).
- `unique_ips` (integer): the number of distinct client IP addresses (the first
  whitespace-separated field on each line).
- `top_path` (string): the request path inside the quoted request line that is
  requested most often (e.g. `/index.html`).

## Success criteria

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of requests in the log.
3. `unique_ips` equals the number of distinct client IP addresses in the log.
4. `top_path` equals the most frequently requested path in the log.
