# OOP Design Plan - Network Tool

## Current Issues
- All functions are procedural (no classes)
- `main.py` has business logic mixed with execution
- No separation of concerns
- `control.py` is empty (should be the controller)

## Recommended Class Structure

### 1. **IPAddress Class** (`core/ip_address.py`)
**Responsibility**: Represent and manipulate IP addresses

**Attributes**:
- `octets: list[int]` - decimal octets
- `binary: list[str]` - binary representation

**Methods**:
- `__init__(self, ip_string: str)` - parse and validate
- `to_binary(self) -> list[str]`
- `to_decimal(self) -> list[int]`
- `__str__(self)` - return "x.x.x.x"

---

### 2. **SubnetMask Class** (`core/subnet_mask.py`)
**Responsibility**: Represent subnet mask with validation

**Attributes**:
- `octets: list[int]`
- `binary: list[str]`
- `cidr: int` - calculated from mask

**Methods**:
- `__init__(self, mask_string: str)`
- `validate_mask(self) -> bool` - check contiguous 1s
- `to_cidr(self) -> int` - count 1s
- `calculate_hosts(self) -> int` - 2^(32-cidr) - 2

---

### 3. **NetworkAnalyzer Class** (`core/network_analyzer.py`)
**Responsibility**: Perform network calculations

**Attributes**:
- `ip: IPAddress`
- `mask: SubnetMask`
- `network_address: IPAddress`
- `broadcast_address: IPAddress`
- `network_class: str` - "Class A/B/C" or "Classless"

**Methods**:
- `__init__(self, ip: IPAddress, mask: SubnetMask)`
- `calculate_network_address(self) -> IPAddress`
- `calculate_broadcast_address(self) -> IPAddress`
- `determine_class(self) -> str` - check first octet
- `is_classful(self) -> bool` - compare with default mask
- `get_default_mask(self) -> SubnetMask` - based on class

---

### 4. **InputValidator Class** (`core/input_output.py`)
**Responsibility**: Handle user input with validation

**Static Methods**:
- `get_ip_address() -> IPAddress` - loop until valid
- `get_subnet_mask() -> SubnetMask` - loop until valid
- `validate_ip_format(ip_string: str) -> bool`

---

### 5. **ReportGenerator Class** (`core/input_output.py`)
**Responsibility**: Generate output file

**Methods**:
- `__init__(self, analyzer: NetworkAnalyzer, student_id: str)`
- `generate_report(self) -> None` - create .txt file
- `format_output(self) -> str` - build content

---

### 6. **NetworkController Class** (`control.py`)
**Responsibility**: Orchestrate the workflow

**Methods**:
- `run(self, student_id: str) -> None`:
  1. Get IP from InputValidator
  2. Get Mask from InputValidator
  3. Create NetworkAnalyzer
  4. Create ReportGenerator
  5. Generate report

---

## File Structure
```
core/
├── __init__.py
├── ip_address.py         # IPAddress class
├── subnet_mask.py        # SubnetMask class
├── network_analyzer.py   # NetworkAnalyzer class
└── input_output.py       # InputValidator + ReportGenerator

control.py                # NetworkController class
main.py                   # Entry point (3-4 lines)
```

---

## Implementation Order
1. **IPAddress** - foundation class
2. **SubnetMask** - depends on similar logic
3. **InputValidator** - uses IPAddress/SubnetMask
4. **NetworkAnalyzer** - core calculations
5. **ReportGenerator** - output formatting
6. **NetworkController** - ties everything together
7. **main.py** - simple entry point

---

## Key OOP Principles Applied
- **Single Responsibility**: Each class has one job
- **Encapsulation**: Data + methods together
- **Separation of Concerns**: Input/Logic/Output separated
- **Reusability**: Classes can be tested independently
- **Clean main.py**: Just instantiate controller and run

---

## Example main.py (Final)
```python
from control import NetworkController

if __name__ == "__main__":
    STUDENT_ID = "123456789"  # Replace with your ID
    controller = NetworkController()
    controller.run(STUDENT_ID)
```
