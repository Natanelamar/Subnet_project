from multiprocessing.util import is_abstract_socket_namespace
from core.utils import *


if __name__ == "__main__":
    ip_address = get_ip_address()
    subnet_mask = get_subnet_mask()
    binary_ip_address = convert_to_binary(ip_address)
    binary_subnet_mask = convert_to_binary(subnet_mask) 
    print(binary_ip_address)
    print(binary_subnet_mask)
    validate_subnet_mask(binary_subnet_mask)
    bin_network_address = find_network_address(binary_ip_address, binary_subnet_mask)
    print(bin_network_address)
    dec_net_address = convert_bin_net_address_to_dec(bin_network_address)
    print(dec_net_address)
    
    class_level = check_class_level(ip_address)
    print(f'The class level is {class_level}')
    
    # Calculate CIDR
    net_cidr = calculate_cidr(binary_subnet_mask)
    print(f'CIDR: /{net_cidr}')
    
    # Check if classful
    is_classful_network = is_classfull(class_level, net_cidr)
    print(f'Is classful: {is_classful_network}')
    
    # Calculate number of hosts
    num_hosts = calculate_num_hosts(net_cidr)
    print(f'Number of usable hosts: {num_hosts}')
    
    # Calculate broadcast address
    bin_broadcast = calculate_broadcast_address(bin_network_address, binary_subnet_mask)
    dec_broadcast = convert_bin_net_address_to_dec(bin_broadcast)
    print(f'Broadcast address: {dec_broadcast}')