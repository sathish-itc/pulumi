import pulumi
from network import Network

location = "WestUS2"

# Reuse the Network component to create **two networks**
dev_network = Network("dev-network", location=location)
prod_network = Network("prod-network", location=location)

# Export outputs
pulumi.export("dev_subnet_id", dev_network.subnet_id)
pulumi.export("prod_subnet_id", prod_network.subnet_id)
pulumi.export("dev_rg_name", dev_network.rg_name)
pulumi.export("prod_rg_name", prod_network.rg_name)
