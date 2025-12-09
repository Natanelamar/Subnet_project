from core.ip_address import IPAddress
from core.subnet_mask import SubnetMask


class NetworkAnalyzer:
    """
    Performs all network calculations.
    Preserves the original calculation logic from utils.py
    """
    
    def __init__(self, ip: IPAddress, mask: SubnetMask):
        """
        Initialize network analyzer and perform all calculations.
        
        Args:
            ip: IPAddress object
            mask: SubnetMask object
        """
        self.ip = ip
        self.mask = mask
        
        # Calculate and cache all values
        self._network_address = self._calculate_network_address()
        self._broadcast_address = self._calculate_broadcast_address()
        self._class_level = self._determine_class()
        self._num_hosts = self._calculate_num_hosts()
    
    def _calculate_network_address(self) -> IPAddress:
        """
        Calculate network address using bitwise AND.
        Uses the original find_network_address() logic from utils.py
        
        Returns:
            IPAddress object representing the network address
        """
        ip_binary = self.ip.to_binary()
        mask_binary = self.mask.to_binary()
        network_address = []
        
        for i in range(len(ip_binary)):
            new_octet = ''
            for j in range(len(ip_binary[i])):
                new_octet += str(int(ip_binary[i][j]) & int(mask_binary[i][j]))
            network_address.append(new_octet)
        
        return IPAddress.from_binary(network_address)
    
    def _calculate_broadcast_address(self) -> IPAddress:
        """
        Calculate broadcast address by setting all host bits to 1.
        Uses the original calculate_broadcast_address() logic from utils.py
        
        Returns:
            IPAddress object representing the broadcast address
        """
        network_binary = self._network_address.to_binary()
        mask_binary = self.mask.to_binary()
        broadcast_address = []
        
        for i in range(len(network_binary)):
            new_octet = ''
            for j in range(len(network_binary[i])):
                if mask_binary[i][j] == '1':
                    new_octet += network_binary[i][j]
                else:
                    new_octet += '1'
            broadcast_address.append(new_octet)
        
        return IPAddress.from_binary(broadcast_address)
    
    def _determine_class(self) -> str:
        """
        Determine network class based on first octet.
        Uses the original check_class_level() logic from utils.py
        
        Returns:
            'A', 'B', or 'C'
        """
        first_octet = self.ip.get_first_octet()
        
        if 1 <= first_octet <= 128:
            return 'A'
        elif 129 <= first_octet <= 191:
            return 'B'
        elif 192 <= first_octet <= 223:
            return 'C'
        return ''
    
    def _calculate_num_hosts(self) -> int:
        """
        Calculate number of usable hosts in the subnet.
        Uses the original calculate_num_hosts() logic from utils.py
        
        Returns:
            Number of usable hosts (2^host_bits - 2)
        """
        cidr = self.mask.get_cidr()
        host_bits = 32 - cidr
        num_hosts = (2 ** host_bits) - 2
        return num_hosts
    
    def is_classful(self) -> bool:
        """
        Check if the network uses classful addressing.
        Uses the original is_classfull() logic from utils.py
        
        Returns:
            True if classful, False if classless
        """
        default_class_cidr = {'A': 8, 'B': 16, 'C': 24}
        cidr = self.mask.get_cidr()
        
        if cidr != default_class_cidr.get(self._class_level, 0):
            return False
        return True
    
    def get_default_mask_for_class(self) -> str:
        """
        Get the default subnet mask for the network class.
        
        Returns:
            Default mask as string (e.g., "255.0.0.0" for Class A)
        """
        default_masks = {
            'A': '255.0.0.0',
            'B': '255.255.0.0',
            'C': '255.255.255.0'
        }
        return default_masks.get(self._class_level, '')
    
    # Getter methods
    def get_network_address(self) -> IPAddress:
        """Get the network address."""
        return self._network_address
    
    def get_broadcast_address(self) -> IPAddress:
        """Get the broadcast address."""
        return self._broadcast_address
    
    def get_class_level(self) -> str:
        """Get the network class (A, B, or C)."""
        return self._class_level
    
    def get_num_hosts(self) -> int:
        """Get the number of usable hosts."""
        return self._num_hosts
    
    def get_cidr(self) -> int:
        """Get the CIDR notation value."""
        return self.mask.get_cidr()
    
    def __str__(self) -> str:
        """
        String representation with key network information.
        """
        return (f"Network: {self._network_address}\n"
                f"Broadcast: {self._broadcast_address}\n"
                f"Class: {self._class_level}\n"
                f"CIDR: /{self.get_cidr()}\n"
                f"Hosts: {self._num_hosts}\n"
                f"Classful: {self.is_classful()}")
