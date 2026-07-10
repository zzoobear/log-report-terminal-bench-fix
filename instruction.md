Read the Apache-style access log at `/app/access.log` and write a JSON report to `/app/report.json`.

The report must satisfy these numbered success criteria:

1. `/app/report.json` exists and contains one valid JSON object with exactly these keys: `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` is a JSON integer equal to the number of non-empty log entries.
3. `unique_ips` is a JSON integer equal to the number of distinct client IP addresses in the first whitespace-delimited field of the log entries.
4. `top_path` is a JSON string equal to the request path that occurs most often inside the quoted request lines. If multiple paths have the same highest count, use the path whose first occurrence appears earliest in `/app/access.log`.

Do not modify `/app/access.log`.

You have 120 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
