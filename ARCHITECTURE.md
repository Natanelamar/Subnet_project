# Architecture Overview

## System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────┐
│                         main.py                              │
│                    (Entry Point - 9 lines)                   │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    NetworkController                         │
│                      (control.py)                            │
│  ┌───────────────────────────────────────────────────────┐  │
│  │  run(student_id)                                      │  │
│  │  1. Get IP from InputValidator                        │  │
│  │  2. Get Mask from InputValidator                      │  │
│  │  3. Create NetworkAnalyzer                            │  │
│  │  4. Display results                                   │  │
│  │  5. Generate report                                   │  │
│  └───────────────────────────────────────────────────────┘  │
└──────┬────────────────────────────┬────────────────┬─────────┘
       │                            │                │
       ▼                            ▼                ▼
┌─────────────┐          ┌──────────────────┐  ┌──────────────┐
│InputValidator│          │ NetworkAnalyzer  │  │ReportGenerator│
│             │          │                  │  │              │
│get_ip()     │          │ Calculations:    │  │format_output()│
│get_mask()   │          │ - Network addr   │  │generate_file()│
│validate()   │          │ - Broadcast addr │  │display()     │
└──────┬──────┘          │ - Class level    │  └──────────────┘
       │                 │ - CIDR           │
       │                 │ - Num hosts      │
       │                 │ - Is classful    │
       │                 └────┬──────┬──────┘
       │                      │      │
       ▼                      ▼      ▼
┌─────────────┐      ┌──────────┐ ┌──────────┐
│  IPAddress  │      │IPAddress │ │SubnetMask│
│             │      │          │ │          │
│_octets      │◄─────┤_octets   │ │_octets   │
│_binary      │      │_binary   │ │_binary   │
│             │      │          │ │_cidr     │
│to_binary()  │      │          │ │          │
│to_decimal() │      │          │ │get_cidr()│
│from_binary()│      │          │ │validate()│
└─────────────┘      └──────────┘ └──────────┘
```

---

## Data Flow

### 1. User Input Phase
```
User Input
    │
    ▼
InputValidator.get_ip_address()
    │
    ├─► validate_input()  [Check format]
    │
    └─► IPAddress(['192', '168', '1', '100'])
            │
            └─► convert to binary
                    │
                    └─► Store in _binary attribute
```

### 2. Calculation Phase
```
NetworkAnalyzer(ip, mask)
    │
    ├─► _calculate_network_address()
    │       │
    │       └─► Bitwise AND on binary representations
    │               │
    │               └─► IPAddress.from_binary()
    │
    ├─► _calculate_broadcast_address()
    │       │
    │       └─► Set host bits to 1
    │               │
    │               └─► IPAddress.from_binary()
    │
    ├─► _determine_class()
    │       │
    │       └─► Check first octet range
    │
    ├─► _calculate_num_hosts()
    │       │
    │       └─► 2^(32-cidr) - 2
    │
    └─► is_classful()
            │
            └─► Compare CIDR with default
```

### 3. Output Phase
```
ReportGenerator(analyzer, student_id)
    │
    ├─► format_output()
    │       │
    │       └─► Build formatted string
    │
    ├─► display_report()
    │       │
    │       └─► Print to console
    │
    └─► generate_report()
            │
            └─► Save to file
```

---

## Class Relationships

### Composition
- `NetworkAnalyzer` **has-a** `IPAddress` (for IP)
- `NetworkAnalyzer` **has-a** `SubnetMask` (for mask)
- `NetworkAnalyzer` **has-a** `IPAddress` (for network address)
- `NetworkAnalyzer` **has-a** `IPAddress` (for broadcast address)
- `ReportGenerator` **has-a** `NetworkAnalyzer`

### Dependencies
- `InputValidator` **creates** `IPAddress` objects
- `InputValidator` **creates** `SubnetMask` objects
- `NetworkController` **uses** `InputValidator`
- `NetworkController` **creates** `NetworkAnalyzer`
- `NetworkController` **creates** `ReportGenerator`

---

## Method Call Sequence

```
main.py
  └─► NetworkController.run()
        ├─► InputValidator.get_ip_address()
        │     └─► IPAddress.__init__()
        │           └─► IPAddress._convert_to_binary()
        │
        ├─► InputValidator.get_subnet_mask()
        │     └─► SubnetMask.__init__()
        │           ├─► SubnetMask._convert_to_binary()
        │           ├─► SubnetMask.validate_mask()
        │           └─► SubnetMask._calculate_cidr()
        │
        ├─► NetworkAnalyzer.__init__(ip, mask)
        │     ├─► NetworkAnalyzer._calculate_network_address()
        │     │     └─► IPAddress.from_binary()
        │     ├─► NetworkAnalyzer._calculate_broadcast_address()
        │     │     └─► IPAddress.from_binary()
        │     ├─► NetworkAnalyzer._determine_class()
        │     └─► NetworkAnalyzer._calculate_num_hosts()
        │
        ├─► NetworkController._display_results(analyzer)
        │     ├─► analyzer.get_network_address()
        │     ├─► analyzer.get_broadcast_address()
        │     ├─► analyzer.get_class_level()
        │     ├─► analyzer.get_num_hosts()
        │     └─► analyzer.is_classful()
        │
        └─► ReportGenerator.__init__(analyzer, student_id)
              ├─► ReportGenerator.format_output()
              └─► ReportGenerator.generate_report()
```

---

## Design Patterns Used

### 1. **Controller Pattern**
- `NetworkController` orchestrates the workflow
- Separates business logic from flow control

### 2. **Facade Pattern**
- `NetworkController` provides simple interface to complex subsystem
- Hides complexity of multiple classes

### 3. **Factory Method Pattern**
- `IPAddress.from_binary()` creates IPAddress from binary
- `InputValidator` creates validated objects

### 4. **Single Responsibility Principle**
- Each class has one clear purpose
- Easy to modify without affecting others

### 5. **Encapsulation**
- Private methods (prefixed with `_`) for internal use
- Public methods for external interface
- Data hidden inside objects

---

## Key Design Decisions

### 1. **Immutable Objects**
- IPAddress and SubnetMask are effectively immutable
- Calculations create new objects rather than modifying existing

### 2. **Eager Calculation**
- NetworkAnalyzer calculates everything in `__init__`
- Results cached for fast access
- Trade-off: memory for speed

### 3. **Static Methods for Input**
- InputValidator uses static methods
- No state needed
- Can be called without instantiation

### 4. **Separation of Concerns**
- Input validation separate from calculation
- Calculation separate from output
- Each layer independent

### 5. **Preserved Logic**
- All original algorithms unchanged
- Only structure reorganized
- Maintains correctness

---

## Extension Points

### Easy to Add:
1. **New IP formats** - Extend IPAddress class
2. **New calculations** - Add methods to NetworkAnalyzer
3. **New output formats** - Extend ReportGenerator
4. **New validation rules** - Extend InputValidator
5. **GUI interface** - Use NetworkController as backend

### Example: Adding IPv6 Support
```python
class IPv6Address(IPAddress):
    def __init__(self, octets: list):
        # Override for 128-bit addresses
        pass
```

### Example: Adding Subnet Splitting
```python
class NetworkAnalyzer:
    def split_subnet(self, num_subnets: int) -> list:
        # Calculate subnet splits
        pass
```

---

## Testing Strategy

### Unit Tests
- Test each class independently
- Mock dependencies
- Test edge cases

### Integration Tests
- Test class interactions
- Test full workflow
- Test with real data

### Example Test Structure
```python
# test_ip_address.py
def test_ip_to_binary():
    ip = IPAddress(['192', '168', '1', '1'])
    assert ip.to_binary() == ['11000000', '10101000', '00000001', '00000001']

# test_network_analyzer.py
def test_network_calculation():
    ip = IPAddress(['192', '168', '1', '100'])
    mask = SubnetMask(['255', '255', '255', '0'])
    analyzer = NetworkAnalyzer(ip, mask)
    assert str(analyzer.get_network_address()) == '192.168.1.0'
```

---

## Performance Considerations

### Time Complexity
- IP/Mask creation: O(1)
- Binary conversion: O(1) - fixed 4 octets
- Network calculations: O(1) - fixed 32 bits
- Overall: O(1) - constant time

### Space Complexity
- Each IPAddress: ~200 bytes
- Each SubnetMask: ~250 bytes
- NetworkAnalyzer: ~1KB (includes 4 IPAddress objects)
- Overall: O(1) - constant space

### Optimization
- Results cached in NetworkAnalyzer
- No redundant calculations
- Efficient string operations

---

## Comparison: Before vs After

### Before (Procedural)
```
main.py (36 lines)
  ├─ All logic mixed together
  ├─ Hard to test
  ├─ Hard to reuse
  └─ Hard to extend

utils.py (114 lines)
  └─ Loose functions
```

### After (OOP)
```
main.py (9 lines)
  └─ Clean entry point

control.py (97 lines)
  └─ NetworkController

core/ (6 files)
  ├─ ip_address.py (89 lines)
  ├─ subnet_mask.py (114 lines)
  ├─ network_analyzer.py (165 lines)
  ├─ input_output.py (153 lines)
  ├─ __init__.py (17 lines)
  └─ utils.py (114 lines - backup)
```

**Benefits:**
- ✓ Better organization
- ✓ Easy to test
- ✓ Easy to reuse
- ✓ Easy to extend
- ✓ Professional structure
