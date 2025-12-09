"""
Quick test to verify the output format matches the specification.
"""
from core import IPAddress, SubnetMask, NetworkAnalyzer
from core.input_output import ReportGenerator

# Test with the example: 192.168.10.130 / 255.255.255.192
ip = IPAddress(['192', '168', '10', '130'])
mask = SubnetMask(['255', '255', '255', '192'])
analyzer = NetworkAnalyzer(ip, mask)

# Generate report
report = ReportGenerator(analyzer, "123456789")

# Display to console
print("Generated Output:")
print("-" * 60)
report.display_report()
print("-" * 60)

# Save to file with automatic IP-based filename
report.generate_report()  # Will create "192.168.10.130.txt"

print("\nExpected Output:")
print("-" * 60)
print("""Input IP: 192.168.10.130
Subnet Mask: 255.255.255.192
Classless
Network Address: 192.168.10.128
Broadcast Address: 192.168.10.191
Number of Hosts in this subnet: 62
CIDR Mask: /26""")
print("-" * 60)
