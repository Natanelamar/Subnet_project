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
    
    def format_output(self) -> str:
        """
        Build formatted string with all network information.
        
        Returns:
            Formatted report string
        """
        output = []
        output.append("=" * 60)
        output.append(f"NETWORK ANALYSIS REPORT - Student ID: {self.student_id}")
        output.append("=" * 60)
        output.append("")
        output.append(f"IP Address:           {self.analyzer.ip}")
        output.append(f"Subnet Mask:          {self.analyzer.mask}")
        output.append(f"CIDR Notation:        /{self.analyzer.get_cidr()}")
        output.append("")
        output.append(f"Network Address:      {self.analyzer.get_network_address()}")
        output.append(f"Broadcast Address:    {self.analyzer.get_broadcast_address()}")
        output.append("")
        output.append(f"Network Class:        {self.analyzer.get_class_level()}")
        output.append(f"Default Mask:         {self.analyzer.get_default_mask_for_class()}")
        output.append(f"Is Classful:          {self.analyzer.is_classful()}")
        output.append("")
        output.append(f"Usable Hosts:         {self.analyzer.get_num_hosts()}")
        output.append("")
        
        # Binary representations
        output.append("Binary Representations:")
        output.append("-" * 60)
        ip_binary = self.analyzer.ip.to_binary()
        mask_binary = self.analyzer.mask.to_binary()
        net_binary = self.analyzer.get_network_address().to_binary()
        bcast_binary = self.analyzer.get_broadcast_address().to_binary()
        
        output.append(f"IP Address:           {'.'.join(ip_binary)}")
        output.append(f"Subnet Mask:          {'.'.join(mask_binary)}")
        output.append(f"Network Address:      {'.'.join(net_binary)}")
        output.append(f"Broadcast Address:    {'.'.join(bcast_binary)}")
        output.append("=" * 60)
        
        return "\n".join(output)
    
    def generate_report(self, filename: str = None) -> None:
        """
        Generate and save report to file.
        
        Args:
            filename: Optional filename. If None, uses student_id.txt
        """
        if filename is None:
            filename = f"network_report_{self.student_id}.txt"
        
        content = self.format_output()
        
        with open(filename, 'w') as f:
            f.write(content)
        
        print(f"\nReport saved to: {filename}")
    
    def display_report(self) -> None:
        """
        Display report to console.
        """
        print(self.format_output())
