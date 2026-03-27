# K3S on OrangePi – Deployment Guide

This guide walks you through deploying a K3S Kubernetes cluster on six OrangePi nodes running Armbian using the [k3s-ansible](https://github.com/k3s-io/k3s-ansible) Ansible collection.

## Cluster Layout

| Role   | Hostname   | IP              |
|--------|------------|-----------------|
| Server | orangepi-1 | 192.168.1.51    |
| Server | orangepi-2 | 192.168.1.52    |
| Server | orangepi-3 | 192.168.1.53    |
| Agent  | orangepi-4 | 192.168.1.54    |
| Agent  | orangepi-5 | 192.168.1.55    |
| Agent  | orangepi-6 | 192.168.1.56    |

**HA mode** is enabled automatically because three server nodes are defined. Embedded etcd requires an odd number of server nodes (3, 5, or 7).

---

## Prerequisites

### Control node (your laptop / workstation)

| Requirement | Notes |
|---|---|
| Ansible ≥ 8.0 (ansible-core ≥ 2.15) | `pip install ansible` |
| `kubectl` | [Install guide](https://kubernetes.io/docs/tasks/tools/#kubectl) |
| `sshpass` | Only needed for the initial SSH key setup step |

### k3s-ansible collection

The collection has already been installed with:

```bash
ansible-galaxy collection install git+https://github.com/k3s-io/k3s-ansible.git
```

To reinstall or pin a specific version, use the bundled requirements file:

```bash
ansible-galaxy collection install -r code/requirements.yaml
```

---

## Step-by-step Deployment

### 1 — Set up passwordless SSH access

Ansible requires passwordless SSH to all nodes. The helper script generates an SSH key pair and pushes it to every node using the default Armbian root password (`1234`).

```bash
cd code/
chmod +x setup-ssh.sh
./setup-ssh.sh
```

> All `ansible-playbook` and `ansible` commands in the rest of this guide are run from inside the `code/` directory.

> **Security note:** Change the root password on every node after the cluster is up:
> ```bash
> ansible all -i inventory.yaml -m command -a "passwd -e root"
> ```

Verify connectivity:

```bash
ansible all -i inventory.yaml -m ping
```

All six nodes should reply with `pong`.

---

### 2 — Generate a secure cluster token

Replace the placeholder `changeme!` in `code/inventory.yaml` with a randomly generated secret:

```bash
openssl rand -base64 64
```

Edit `code/inventory.yaml` and set the value:

```yaml
token: "<paste-the-generated-value-here>"
```

Optionally encrypt the token with ansible-vault to avoid storing it in plain text:

```bash
ansible-vault encrypt_string '<your-token>' --name token
```

Paste the resulting `!vault |` block into `inventory.yaml` in place of the plain-text value.

---

### 3 — (Optional) Verify inventory

Do a dry-run to confirm Ansible can reach all nodes and resolve variables correctly:

```bash
ansible-inventory -i inventory.yaml --list
```

---

### 4 — Deploy K3S

Run the site playbook. Because the collection was installed via `ansible-galaxy`, use the collection-namespaced playbook name:

```bash
ansible-playbook k3s.orchestration.site -i inventory.yaml
```

The playbook will:
1. Install K3S on all three server nodes and bootstrap the embedded etcd cluster.
2. Join the three agent nodes to the cluster.
3. Copy the kubeconfig to `~/.kube/config` on your control node (merged under the `k3s-ansible` context).

Expected runtime: **5–15 minutes** depending on download speed.

---

### 5 — Verify the cluster

```bash
kubectl config use-context k3s-ansible
kubectl get nodes -o wide
```

You should see all six nodes in `Ready` state:

```
NAME         STATUS   ROLES                       AGE   VERSION
orangepi-1   Ready    control-plane,etcd,master   ...   v1.31.x+k3s1
orangepi-2   Ready    control-plane,etcd,master   ...   v1.31.x+k3s1
orangepi-3   Ready    control-plane,etcd,master   ...   v1.31.x+k3s1
orangepi-4   Ready    <none>                      ...   v1.31.x+k3s1
orangepi-5   Ready    <none>                      ...   v1.31.x+k3s1
orangepi-6   Ready    <none>                      ...   v1.31.x+k3s1
```

---

## Upgrading K3S

Update `k3s_version` in `code/inventory.yaml`, then run:

```bash
ansible-playbook k3s.orchestration.upgrade -i inventory.yaml
```

---

## Re-fetching the kubeconfig

If you need a fresh copy of the kubeconfig without re-running the full playbook:

```bash
ansible-playbook k3s.orchestration.site -i inventory.yaml --tags kubeconfig
```

---

## Uninstalling / resetting the cluster

> This will delete all workloads and cluster state.

```bash
ansible-playbook k3s.orchestration.reset -i inventory.yaml
```

---

## Troubleshooting

| Problem | Resolution |
|---|---|
| `SSH timeout` on a node | Check the node is powered on and the IP in `inventory.yaml` matches |
| `Permission denied (publickey)` | Re-run `setup-ssh.sh` for the affected node |
| Node stuck in `NotReady` | SSH into the node and check `journalctl -u k3s -f` (server) or `journalctl -u k3s-agent -f` (agent) |
| etcd quorum lost | Requires at least 2 of 3 server nodes to be available. Restore the failed node using the [K3S cluster reset docs](https://docs.k3s.io/datastore/ha-embedded#how-to-restore-a-cluster-to-restore-the-cluster) |
| Armbian blocks root SSH | Edit `/etc/ssh/sshd_config` on the node and set `PermitRootLogin yes`, then `systemctl restart sshd` |

---

## File Reference

| File | Purpose |
|---|---|
| `code/inventory.yaml` | Ansible inventory — cluster IPs, user, K3S version, token |
| `code/requirements.yaml` | Ansible Galaxy collection dependency |
| `code/setup-ssh.sh` | Generates SSH key and pushes it to all nodes |
| `code/IPS.md` | Node hostname → IP mapping |
| `code/README-Ansible-K3S.md` | Upstream k3s-ansible documentation |
