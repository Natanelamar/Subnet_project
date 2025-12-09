class IPAddress:
    """
    Represents an IP address with decimal and binary representations.
    Preserves the original conversion logic from utils.py
    """
    
    def __init__(self, octets: list):
        """
        Initialize IP address from list of decimal octets (as strings or ints).
        
        Args:
            octets: List of 4 octets, e.g., ['192', '168', '1', '0']
        """
        # Store as strings to match original format
        self._octets = [str(octet) for octet in octets]
        # Calculate and cache binary representation
        self._binary = self._convert_to_binary()
    
    def _convert_to_binary(self) -> list:
        """
        Convert decimal octets to binary representation.
        Uses the original convert_to_binary() logic from utils.py
        
        Returns:
            List of 8-bit binary strings, e.g., ['11000000', '10101000', '00000001', '00000000']
        """
        binary = []
        for octet in self._octets:
            binary.append(format(int(octet), "08b"))
        return binary
    
    def to_binary(self) -> list:
        """
        Get binary representation of IP address.
        
        Returns:
            List of 8-bit binary strings
        """
        return self._binary
    
    def to_decimal(self) -> list:
        """
        Get decimal representation as list of integers.
        
        Returns:
            List of 4 integers, e.g., [192, 168, 1, 0]
        """
        return [int(octet) for octet in self._octets]
    
    def get_first_octet(self) -> int:
        """
        Get the first octet as integer (used for class determination).
        
        Returns:
            First octet as integer
        """
        return int(self._octets[0])
    
    def __str__(self) -> str:
        """
        String representation in dotted decimal notation.
        
        Returns:
            String like "192.168.1.0"
        """
        return ".".join(self._octets)
    
    def __repr__(self) -> str:
        """
        Developer-friendly representation.
        """
        return f"IPAddress('{self}')"
    
    @staticmethod
    def from_binary(binary_octets: list):
        """
        Create IPAddress from binary representation.
        Uses the original convert_bin_net_address_to_dec() logic from utils.py
        
        Args:
            binary_octets: List of 8-bit binary strings
            
        Returns:
            IPAddress object
        """
        dec_octets = []
        for octet in binary_octets:
            dec_octets.append(int(octet, 2))
        return IPAddress(dec_octets)
