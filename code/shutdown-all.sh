#!/bin/bash

# Script to shut down all Orange Pi nodes using Ansible
# Uses the inventory.yaml file in the current directory

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
INVENTORY="${SCRIPT_DIR}/inventory.yaml"
PLAYBOOK="${SCRIPT_DIR}/shutdown.yml"

if [ ! -f "$INVENTORY" ]; then
    echo "Error: Inventory file $INVENTORY not found."
    exit 1
fi

if [ ! -f "$PLAYBOOK" ]; then
    echo "Error: Playbook $PLAYBOOK not found."
    exit 1
fi

echo "Shutting down all Orange Pi nodes in the cluster..."
ansible-playbook "$PLAYBOOK" -i "$INVENTORY"

echo "Shutdown commands sent to all nodes."
