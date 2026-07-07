# Log Report Generator

You have been provided with an HTTP access log file named `access.log` in your current working directory.

Your objective is to write and execute a script that parses this log file and generates a summary report in JSON format. The output must be saved to a file named `report.json` in the same directory.

## Success Criteria

Your solution will be evaluated automatically. To pass, your `report.json` must strictly satisfy the following criteria:

1. **File Name and Format:** You must produce a valid JSON file exactly named `report.json`. The root structure of the JSON file must be an object (dictionary).
2. **Total Requests:** The JSON object must contain a `total_requests` key (integer) representing the exact total number of log entries parsed from `access.log`.
3. **Unique IPs:** The JSON object must contain a `unique_ips` key (integer) representing the exact count of unique IP addresses present in the log file.
4. **Status Codes:** The JSON object must contain a `status_codes` key. Its value must be an object (dictionary) where each key is a parsed HTTP status code (formatted as a string, e.g., "200", "404") and its corresponding value is the integer count of how many times that status code appeared in the log file.
