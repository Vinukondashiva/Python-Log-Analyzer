ip_counts = {}

with open("apache_logs", "r") as file:
    for line in file:
        if "404" in line:
            ip = line.split()[0]
            if ip in ip_counts:
                ip_counts[ip] = ip_counts[ip] + 1
            else:
                ip_counts[ip] = 1

sorted_ips = sorted(ip_counts.items(), key=lambda item: item[1], reverse=True)

with open("security_report.txt", "w") as report_file:
    report_file.write("## Security Log Analysis Report ##\n")
    report_file.write("================================\n\n")
    
    # Nee idea #1: Total unique IPs ni add cheddam
    report_file.write(f"Total Unique IP Addresses with 404 errors: {len(ip_counts)}\n\n")

    report_file.write("--- Top 5 IP Addresses Causing '404' Errors ---\n")
    
    # Nee idea #2: List nunchi kevalam top 5 ni teesukundam
    top_5_ips = sorted_ips[:5]
    
    # A top 5 list meeda matrame loop cheddam
    for ip, count in top_5_ips:
        report_line = f"IP Address: {ip} \t Count: {count}\n"
        report_file.write(report_line)

print("Analysis complete! Final report with your new features is saved.")
