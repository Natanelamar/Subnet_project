from core.ip_address import IPAddress
from core.subnet_mask import SubnetMask
from core.network_analyzer import NetworkAnalyzer


class InputValidator:
    """
    Handles user input with validation.
    Preserves the original validation logic from utils.py
    """
    
    @staticmethod
    def validate_input(input_list: list) -> bool:
        """
        Validate that input is 4 octets, all digits, in range 0-255.
        Uses the original validate_input() logic from utils.py
        
        Args:
            input_list: List of strings representing octets
            
        Returns:
            True if valid, False otherwise
        """
        if len(input_list) != 4:
            print("Invalid input. Please enter a valid IP address.")
            return False
        for i in input_list:
            if not i.isdigit():
                print("Invalid input. Please enter a valid IP address.")
                return False
            if int(i) < 0 or int(i) > 255:
                print("Invalid input. Please enter a valid IP address.")
                return False
        return True
    
    @staticmethod
    def get_ip_address() -> IPAddress:
        """
        Prompt user for IP address until valid input is received.
        Uses the original get_ip_address() logic from utils.py
        
        Returns:
            IPAddress object
        """
        while True:
            ip_address = input("Enter IP address: ").split(".")
            if InputValidator.validate_input(ip_address):
                return IPAddress(ip_address)
    
    @staticmethod
    def get_subnet_mask() -> SubnetMask:
        """
        Prompt user for subnet mask until valid input is received.
        Uses the original get_subnet_mask() logic from utils.py
        
        Returns:
            SubnetMask object
            
        Raises:
            ValueError: If mask validation fails (non-contiguous 1s)
        """
        while True:
            subnet_mask = input("Enter subnet mask: ").split(".")
            if InputValidator.validate_input(subnet_mask):
                try:
                    return SubnetMask(subnet_mask)
                except ValueError:
                    # SubnetMask constructor will print error message
                    # Continue loop to ask for input again
                    continue


class ReportGenerator:
    """
    Generates formatted output reports for network analysis.
    Each line has its own dedicated function.
    """
    
    def __init__(self, analyzer: NetworkAnalyzer, student_id: str):
        """
        Initialize report generator.
        
        Args:
            analyzer: NetworkAnalyzer object with calculated values
            student_id: Student ID for the report
        """
        self.analyzer = analyzer
        self.student_id = student_id
    
    def _add_input_ip_line(self) -> str:
        """Add the Input IP line."""
        return f"Input IP: {self.analyzer.ip}"
    
    def _add_subnet_mask_line(self) -> str:
        """Add the Subnet Mask line."""
        return f"Subnet Mask: {self.analyzer.mask}"
    
    def _add_classful_status_line(self) -> str:
        """Add the Classful/Classless line."""
        if self.analyzer.is_classful():
            return "Classful"
        else:
            return "Classless"
    
    def _add_network_address_line(self) -> str:
        """Add the Network Address line."""
        return f"Network Address: {self.analyzer.get_network_address()}"
    
    def _add_broadcast_address_line(self) -> str:
        """Add the Broadcast Address line."""
        return f"Broadcast Address: {self.analyzer.get_broadcast_address()}"
    
    def _add_num_hosts_line(self) -> str:
        """Add the Number of Hosts line."""
        return f"Number of Hosts in this subnet: {self.analyzer.get_num_hosts()}"
    
    def _add_cidr_mask_line(self) -> str:
        """Add the CIDR Mask line."""
        return f"CIDR Mask: /{self.analyzer.get_cidr()}"
    
    def format_output(self) -> str:
        """
        Build formatted string with all network information.
        Uses dedicated function for each line.
        
        Returns:
            Formatted report string matching exact specification
        """
        output = []
        
        # Add each line using its dedicated function
        output.append(self._add_input_ip_line())
        output.append(self._add_subnet_mask_line())
        output.append(self._add_classful_status_line())
        output.append(self._add_network_address_line())
        output.append(self._add_broadcast_address_line())
        output.append(self._add_num_hosts_line())
        output.append(self._add_cidr_mask_line())
        
        return "\n".join(output)
    
    def generate_report(self, filename: str = None) -> None:
        """
        Generate and save report to file.
        Each IP gets a unique filename based on the IP address.
        
        Args:
            filename: Optional filename. If None, uses IP address as filename
        """
        if filename is None:
            # Use IP address as filename (e.g., "192.168.10.130.txt")
            filename = f"{self.analyzer.ip}.txt"
        
        content = self.format_output()
        
        with open(filename, 'w') as f:
            f.write(content)
        
        print(f"\nReport saved to: {filename}")
    
    def display_report(self) -> None:
        """
        Display report to console.
        """
        print(self.format_output())
