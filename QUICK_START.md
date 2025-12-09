# Quick Start Guide

## Running the Program

### Simple Usage
```bash
python3 main.py
```

Then follow the prompts:
1. Enter IP address (e.g., `192.168.1.100`)
2. Enter subnet mask (e.g., `255.255.255.0`)
3. View results and generated report file

---

## Using Classes Directly

### Example 1: Basic Network Analysis
```python
from core import IPAddress, SubnetMask, NetworkAnalyzer

# Create IP and mask
ip = IPAddress(['192', '168', '1', '100'])
mask = SubnetMask(['255', '255', '255', '0'])

# Analyze
analyzer = NetworkAnalyzer(ip, mask)

# Print results
print(f"Network: {analyzer.get_network_address()}")
print(f"Broadcast: {analyzer.get_broadcast_address()}")
print(f"Hosts: {analyzer.get_num_hosts()}")
```

### Example 2: Using the Controller
```python
from control import NetworkController

controller = NetworkController()
controller.run(student_id="123456789", save_report=True)
```

### Example 3: Generate Report Only
```python
from core import IPAddress, SubnetMask, NetworkAnalyzer
from core.input_output import ReportGenerator

ip = IPAddress(['10', '0', '0', '1'])
mask = SubnetMask(['255', '0', '0', '0'])
analyzer = NetworkAnalyzer(ip, mask)

report = ReportGenerator(analyzer, "123456789")
report.display_report()  # Print to console
report.generate_report()  # Save to file
```

---

## Class Reference

### IPAddress
```python
ip = IPAddress(['192', '168', '1', '1'])
ip.to_binary()          # ['11000000', '10101000', '00000001', '00000001']
ip.to_decimal()         # [192, 168, 1, 1]
ip.get_first_octet()    # 192
str(ip)                 # "192.168.1.1"
```

### SubnetMask
```python
mask = SubnetMask(['255', '255', '255', '0'])
mask.get_cidr()         # 24
mask.to_binary()        # ['11111111', '11111111', '11111111', '00000000']
mask.validate_mask()    # True
str(mask)               # "255.255.255.0"
```

### NetworkAnalyzer
```python
analyzer = NetworkAnalyzer(ip, mask)
analyzer.get_network_address()      # IPAddress object
analyzer.get_broadcast_address()    # IPAddress object
analyzer.get_class_level()          # 'A', 'B', or 'C'
analyzer.get_num_hosts()            # Number of usable hosts
analyzer.is_classful()              # True or False
analyzer.get_cidr()                 # CIDR value
```

---

## Common Network Examples

### Class A Network
```python
ip = IPAddress(['10', '0', '0', '1'])
mask = SubnetMask(['255', '0', '0', '0'])
# Result: Class A, /8, 16,777,214 hosts
```

### Class B Network
```python
ip = IPAddress(['172', '16', '0', '1'])
mask = SubnetMask(['255', '255', '0', '0'])
# Result: Class B, /16, 65,534 hosts
```

### Class C Network
```python
ip = IPAddress(['192', '168', '1', '1'])
mask = SubnetMask(['255', '255', '255', '0'])
# Result: Class C, /24, 254 hosts
```

### Classless Network (CIDR)
```python
ip = IPAddress(['192', '168', '1', '1'])
mask = SubnetMask(['255', '255', '255', '128'])
# Result: Class C, /25, 126 hosts, NOT classful
```

---

## Customizing the Student ID

Edit `main.py` line 5:
```python
STUDENT_ID = "YOUR_ID_HERE"
```

---

## Output Files

The program generates: `network_report_[STUDENT_ID].txt`

Example: `network_report_123456789.txt`

---

## Troubleshooting

### Import Error
If you get import errors, make sure you're running from the project root:
```bash
cd /path/to/network_tool
python3 main.py
```

### Invalid Subnet Mask
Subnet masks must have contiguous 1s followed by 0s.
- ✓ Valid: `255.255.255.0` (binary: 11111111.11111111.11111111.00000000)
- ✗ Invalid: `255.255.0.255` (binary: 11111111.11111111.00000000.11111111)

### Invalid IP Address
- Must be 4 octets separated by dots
- Each octet must be 0-255
- Must be all digits

---

## File Locations

- **Main entry**: `main.py`
- **Controller**: `control.py`
- **Core classes**: `core/` directory
- **Old version**: `main_old.py` (backup)
- **Original functions**: `core/utils.py` (reference)
