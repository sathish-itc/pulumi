import pulumi
from pulumi_azure_native import resources, network

# Define a reusable Network component
class Network(pulumi.ComponentResource):
    def __init__(self, name: str, location: str, opts: pulumi.ResourceOptions = None):
        super().__init__("custom:network:Network", name, {}, opts)

        # Resource Group
        self.rg = resources.ResourceGroup(
            f"{name}-rg",
            location=location,
            opts=pulumi.ResourceOptions(parent=self)
        )

        # Virtual Network
        self.vnet = network.VirtualNetwork(
            f"{name}-vnet",
            resource_group_name=self.rg.name,
            address_space={"address_prefixes": ["10.0.0.0/16"]},
            location=location,
            opts=pulumi.ResourceOptions(parent=self)
        )

        # Subnet
        self.subnet = network.Subnet(
            f"{name}-subnet",
            resource_group_name=self.rg.name,
            virtual_network_name=self.vnet.name,
            address_prefix="10.0.1.0/24",
            opts=pulumi.ResourceOptions(parent=self)
        )

        # Expose outputs for other code to use
        self.subnet_id = self.subnet.id
        self.vnet_id = self.vnet.id
        self.rg_name = self.rg.name

        self.register_outputs({
            "subnet_id": self.subnet_id,
            "vnet_id": self.vnet_id,
            "rg_name": self.rg_name
        })
