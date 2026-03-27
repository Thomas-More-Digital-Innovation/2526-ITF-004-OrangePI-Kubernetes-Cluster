#!/usr/bin/env bash
# setup-ssh.sh
# Generates an SSH key pair (if needed) and copies the public key to every
# OrangePi node so Ansible can connect without a password.
#
# Prerequisites:
#   - ssh-keygen and ssh-copy-id are installed on this machine
#   - All nodes are reachable on the network
#   - Root password on each node is "1234" (Armbian default)
#
# Usage:
#   chmod +x setup-ssh.sh
#   ./setup-ssh.sh

set -euo pipefail

KEY_FILE="${HOME}/.ssh/id_ed25519_k3s"
ROOT_PASSWORD="1234"

NODES=(
  "192.168.1.51"   # orangepi-1
  "192.168.1.52"  # orangepi-2
  "192.168.1.53"  # orangepi-3
  "192.168.1.54"  # orangepi-4
  "192.168.1.55"  # orangepi-5
  "192.168.1.56"   # orangepi-6
)

# ── 1. Generate SSH key (skip if it already exists) ─────────────────────────
if [[ ! -f "${KEY_FILE}" ]]; then
  echo "[*] Generating SSH key at ${KEY_FILE} ..."
  ssh-keygen -t ed25519 -f "${KEY_FILE}" -N "" -C "k3s-orangepi"
else
  echo "[*] SSH key ${KEY_FILE} already exists, skipping generation."
fi

# ── 2. Install sshpass if not present (needed for password-based ssh-copy-id) ─
if ! command -v sshpass &>/dev/null; then
  echo "[*] Installing sshpass ..."
  sudo apt-get install -y sshpass 2>/dev/null || \
  sudo dnf install -y sshpass 2>/dev/null || \
  brew install hudochenkov/sshpass/sshpass 2>/dev/null || \
  { echo "[!] Could not install sshpass automatically. Install it manually and re-run."; exit 1; }
fi

# ── 3. Copy public key to each node ─────────────────────────────────────────
for NODE in "${NODES[@]}"; do
  echo "[*] Copying SSH key to root@${NODE} ..."
  sshpass -p "${ROOT_PASSWORD}" ssh-copy-id \
    -i "${KEY_FILE}.pub" \
    -o StrictHostKeyChecking=no \
    -o ConnectTimeout=10 \
    "root@${NODE}" && echo "    [OK] ${NODE}" || echo "    [FAIL] ${NODE} — check connectivity or password"
done

echo ""
echo "[✓] Done. Test connectivity with:"
echo "    ansible all -i inventory.yaml -m ping"
