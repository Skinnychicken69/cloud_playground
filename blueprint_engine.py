# 1. We define the blueprint using the 'class' keyword
class FirewallNode:
    
    # 2. The Constructor: This initializes the object's traits when it's born
    def __init__(self, node_name, interface_ip):
        self.name = node_name          # Attribute: The name of this firewall
        self.ip = interface_ip         # Attribute: Its network address
        self.blocked_ips = []          # Attribute: Its custom blacklist
        
    # 3. A Method: An action this specific firewall object can perform
    def block_address(self, target_ip):
        if target_ip in self.blocked_ips:
            self.blocked_ips.remove(target_ip)
            print(f"[{self.name}] SUCCESS: Unblocked {target_ip}!")
        else:
            print(f"[{self.name}] Error {target_ip} wasn't even blocked.")

# ==========================================
# TESTING OUR BLUEPRINT (The Execution Zone)
# ==========================================

# We spawn TWO completely independent firewall objects from the same blueprint!
alpha_defense = FirewallNode("Alpha-Gate", "10.0.0.1")
omega_defense = FirewallNode("Omega-Core", "192.168.1.254")

# Let's tell Alpha-Gate to execute its defense method
alpha_defense.block_address("185.220.101.5")
