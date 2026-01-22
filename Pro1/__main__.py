"""Pulumi Azure Storage Account example using require_secret for storage account name"""

import pulumi
from pulumi_azure_native import resources, storage

# Read stack configuration
config = pulumi.Config()

# Required plain value
resource_group_name = config.require("resource_group_name")

# Required secret value
storage_account_name = config.require_secret("storage_account_name")

# Optional plain value with default
location = config.get("azure-native:location") or "WestUS2"

# Create Resource Group
resource_group = resources.ResourceGroup(
    "rg",
    resource_group_name=resource_group_name,
    location=location
)

# Create Storage Account
account = storage.StorageAccount(
    "storage",
    account_name=storage_account_name,
    resource_group_name=resource_group.name,
    sku={"name": storage.SkuName.STANDARD_LRS},
    kind=storage.Kind.STORAGE_V2,
)

# Export storage account name (secret remains encrypted in outputs)
pulumi.export("storage_account_name", account.name)

