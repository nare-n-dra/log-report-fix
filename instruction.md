There is an access log at /app/access.log in Apache combined-log format.

Parse it and write a JSON report to /app/report.json. Your report must satisfy
all of the following, in order:

1. /app/report.json exists and contains a single valid JSON object.
2. It has an integer field total_requests equal to the total number of log
   lines (requests) in /app/access.log.
3. It has an integer field unique_ips equal to the number of distinct client
   IP addresses that appear in the log.
4. It has a string field top_path equal to the request path (e.g.
   /index.html) that appears most often across all requests. If multiple
   paths are tied for the highest count, any one of the tied paths is
   accepted.

Example output shape:
{"total_requests": 6, "unique_ips": 3, "top_path": "/index.html"}