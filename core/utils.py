
from email.policy import default


def get_ip_address():
    while True:
        ip_address = input("Enter IP address: ").split(".")
        if validate_input(ip_address):
            return ip_address

def get_subnet_mask():
    while True:
        subnet_mask = input("Enter subnet mask: ").split(".")
        if validate_input(subnet_mask):
            return subnet_mask

def validate_input(input : list):
    if len(input) != 4:
        print("Invalid input. Please enter a valid IP address.")
        return False
    for i in input:
        if not i.isdigit():
            print("Invalid input. Please enter a valid IP address.")
            return False
        if int(i) < 0 or int(i) > 255:
            print("Invalid input. Please enter a valid IP address.")
            return False
    return True


def convert_to_binary(input : list):
    binary = []
    for i in input:
        binary.append(format(int(i), "08b"))
    return binary

def validate_subnet_mask(input : list):
    full_binary = ''.join(input)
    seen_zero = False
    for bit in full_binary:
        if bit == '0':
            seen_zero = True
        elif bit == '1' and seen_zero:
            print("Invalid input. Please enter a valid subnet mask.")
            return False
    return True

def find_network_address(ip_address : list, subnet_mask : list):
    network_address = []
    for i in range(len(ip_address)):
        new_octet = ''
        for j in range(len(ip_address[i])):
             new_octet += str(int(ip_address[i][j])& int(subnet_mask[i][j]))
        network_address.append(new_octet)
    return network_address
        
        
    
def convert_bin_net_address_to_dec(bin_network_address: list):
    dec_net_address = []
    for octet in bin_network_address:
        dec_net_address.append(int(octet, 2))
    return dec_net_address

def check_class_level(ip_address : list):
    class_level = ''
    first_ip_octet = int(ip_address[0])

    if 1 <= first_ip_octet <= 128:
        class_level = 'A'
    
    elif 129 <= first_ip_octet <= 191:
        class_level = 'B'
    elif 129 <= first_ip_octet <= 223:
        class_level = "C"
    return class_level

def calculate_cidr(binary_subnet_mask):
    ones_counter = 0
    for octet in binary_subnet_mask:
        for char in octet:
            if char == "1":
                ones_counter += 1
    return ones_counter


def is_classfull(class_level, net_cidr):
    default_class_cidr = {'A': 8 , 'B': 16, 'C': 24}
    if net_cidr != default_class_cidr[class_level]:
        return False
    return True



def calculate_num_hosts(net_cidr):
    host_bits = 32 - net_cidr
    num_hosts = (2 ** host_bits) - 2
    return num_hosts

def calculate_broadcast_address(bin_network_address: list, binary_subnet_mask: list):

    broadcast_address = []
    
    for i in range(len(bin_network_address)):
        new_octet = ''
        for j in range(len(bin_network_address[i])):
            if binary_subnet_mask[i][j] == '1':
                new_octet += bin_network_address[i][j]
            else:
                new_octet += '1'
        broadcast_address.append(new_octet)
    
    return broadcast_address
