#!/bin/bash

set -e

echo "[*] Eliminando laboratorio anterior..."

ip netns del nsA 2>/dev/null || true
ip netns del nsB 2>/dev/null || true

echo "[*] Creando namespaces..."

ip netns add nsA
ip netns add nsB

echo "[*] Creando par veth..."

ip link add vethA type veth peer name vethB

echo "[*] Moviendo interfaces..."

ip link set vethA netns nsA
ip link set vethB netns nsB

echo "[*] Configurando MAC..."

ip netns exec nsA ip link set dev vethA address 02:00:00:00:00:01
ip netns exec nsB ip link set dev vethB address 02:00:00:00:00:02

echo "[*] Levantando interfaces..."

ip netns exec nsA ip link set lo up
ip netns exec nsB ip link set lo up

ip netns exec nsA ip link set vethA up
ip netns exec nsB ip link set vethB up

echo
echo "=================================="
echo " Laboratorio listo"
echo "=================================="
echo
echo "Namespace A : nsA"
echo "Interface   : vethA"
echo "MAC         : 02:00:00:00:00:01"
echo
echo "Namespace B : nsB"
echo "Interface   : vethB"
echo "MAC         : 02:00:00:00:00:02"
echo
