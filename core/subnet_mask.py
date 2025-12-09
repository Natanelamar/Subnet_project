class SubnetMask:
    """
    Represents a subnet mask with validation and CIDR calculation.
    Preserves the original validation logic from utils.py
    """
    
    def __init__(self, octets: list):
        """
        Initialize subnet mask from list of decimal octets.
        
        Args:
            octets: List of 4 octets, e.g., ['255', '255', '255', '0']
            
        Raises:
            ValueError: If subnet mask is invalid (non-contiguous 1s)
        """
        # Store as strings to match original format
        self._octets = [str(octet) for octet in octets]
        # Convert to binary
        self._binary = self._convert_to_binary()
        # Validate the mask
        if not self.validate_mask():
            raise ValueError("Invalid subnet mask: must have contiguous 1s followed by 0s")
        # Calculate and cache CIDR
        self._cidr = self._calculate_cidr()
    
    def _convert_to_binary(self) -> list:
        """
        Convert decimal octets to binary representation.
        Uses the same logic as IPAddress.
        
        Returns:
            List of 8-bit binary strings
        """
        binary = []
        for octet in self._octets:
            binary.append(format(int(octet), "08b"))
        return binary
    
    def validate_mask(self) -> bool:
        """
        Validate that subnet mask has contiguous 1s followed by 0s.
        Uses the original validate_subnet_mask() logic from utils.py
        
        Returns:
            True if valid, False otherwise
        """
        full_binary = ''.join(self._binary)
        seen_zero = False
        for bit in full_binary:
            if bit == '0':
                seen_zero = True
            elif bit == '1' and seen_zero:
                print("Invalid input. Please enter a valid subnet mask.")
                return False
        return True
    
    def _calculate_cidr(self) -> int:
        """
        Calculate CIDR notation by counting 1s in the mask.
        Uses the original calculate_cidr() logic from utils.py
        
        Returns:
            CIDR value (0-32)
        """
        ones_counter = 0
        for octet in self._binary:
            for char in octet:
                if char == "1":
                    ones_counter += 1
        return ones_counter
    
    def to_binary(self) -> list:
        """
        Get binary representation of subnet mask.
        
        Returns:
            List of 8-bit binary strings
        """
        return self._binary
    
    def get_cidr(self) -> int:
        """
        Get CIDR notation value.
        
        Returns:
            CIDR value (e.g., 24 for /24)
        """
        return self._cidr
    
    def to_decimal(self) -> list:
        """
        Get decimal representation as list of integers.
        
        Returns:
            List of 4 integers, e.g., [255, 255, 255, 0]
        """
        return [int(octet) for octet in self._octets]
    
    def __str__(self) -> str:
        """
        String representation in dotted decimal notation.
        
        Returns:
            String like "255.255.255.0"
        """
        return ".".join(self._octets)
    
    def __repr__(self) -> str:
        """
        Developer-friendly representation.
        """
        return f"SubnetMask('{self}' /{self._cidr})"
