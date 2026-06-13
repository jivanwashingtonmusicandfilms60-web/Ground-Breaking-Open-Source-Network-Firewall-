from unlimited_network_firewall.network import Network
from unlimited_network_firewall.firewall import Firewall

net = Network()
fw = Firewall()

net.add_node("Node A")
net.add_node("Node B")

fw.add_rule("ALLOW Node A")
fw.add_rule("DENY Node B")

print(net.list_nodes())
print(fw.list_rules())
