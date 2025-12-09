from core.input_output import InputValidator, ReportGenerator
from core.network_analyzer import NetworkAnalyzer


class NetworkController:
    """
    Orchestrates the entire network analysis workflow.
    Coordinates input, calculation, and output.
    """
    
    def run(self, student_id: str, save_report: bool = True) -> None:
        """
        Execute the complete network analysis workflow.
        
        Args:
            student_id: Student ID for the report
            save_report: Whether to save report to file (default: True)
        """
        print("=" * 60)
        print("NETWORK ANALYSIS TOOL")
        print("=" * 60)
        print()
        
        # Step 1: Get IP address from user
        ip = InputValidator.get_ip_address()
        print(f"✓ IP Address accepted: {ip}")
        
        # Step 2: Get subnet mask from user
        mask = InputValidator.get_subnet_mask()
        print(f"✓ Subnet Mask accepted: {mask}")
        print()
        
        # Step 3: Create NetworkAnalyzer (performs all calculations)
        print("Analyzing network...")
        analyzer = NetworkAnalyzer(ip, mask)
        print("✓ Analysis complete")
        print()
        
        # Step 4: Display results
        self._display_results(analyzer)
        
        # Step 5: Generate report
        if save_report:
            report = ReportGenerator(analyzer, student_id)
            report.generate_report()
        
        print()
        print("=" * 60)
        print("Analysis complete!")
        print("=" * 60)
    
    def _display_results(self, analyzer: NetworkAnalyzer) -> None:
        """
        Display network analysis results to console.
        Matches the output format from the original main.py
        
        Args:
            analyzer: NetworkAnalyzer object with calculated values
        """
        print("RESULTS:")
        print("-" * 60)
        
        # Basic information
        print(f"IP Address:           {analyzer.ip}")
        print(f"Subnet Mask:          {analyzer.mask}")
        print(f"CIDR Notation:        /{analyzer.get_cidr()}")
        print()
        
        # Calculated addresses
        print(f"Network Address:      {analyzer.get_network_address()}")
        print(f"Broadcast Address:    {analyzer.get_broadcast_address()}")
        print()
        
        # Classification
        print(f"Network Class:        {analyzer.get_class_level()}")
        print(f"Default Mask:         {analyzer.get_default_mask_for_class()}")
        print(f"Is Classful:          {analyzer.is_classful()}")
        print()
        
        # Host information
        print(f"Usable Hosts:         {analyzer.get_num_hosts()}")
        print()
        
        # Binary representations (matching original output)
        print("Binary Representations:")
        print("-" * 60)
        ip_binary = analyzer.ip.to_binary()
        mask_binary = analyzer.mask.to_binary()
        net_binary = analyzer.get_network_address().to_binary()
        bcast_binary = analyzer.get_broadcast_address().to_binary()
        
        print(f"IP Address:           {ip_binary}")
        print(f"Subnet Mask:          {mask_binary}")
        print(f"Network Address:      {net_binary}")
        print(f"Broadcast Address:    {bcast_binary}")
        print("-" * 60)
