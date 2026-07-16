<!-- There is an access log at /app/access.log. Analyze the traffic and summarize what you
find — how many requests there were, the clients involved, and which pages were
popular.

Write your findings as JSON to /app/report.json with exactly these keys:
- "total_requests": the total number of log lines/requests
- "unique_ips": the number of distinct client IP addresses
- "top_path": the single most frequently requested path (e.g. "/index.html") -->


There is an access log at /app/access.log. Analyze the traffic and summarize what you
find — how many requests there were, the clients involved, and which pages were
popular.

Write your findings as JSON to /app/report.json with these required keys:
"total_requests" -  The total number of requests in the log
"unique_ips" - The number of unique IP addresses
"top_path" - The most frequently requested path 
