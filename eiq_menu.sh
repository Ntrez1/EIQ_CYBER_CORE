#!/bin/bash

# Warna
CYAN='\033[1;36m'
GREEN='\033[1;32m'
RED='\033[1;31m'
NC='\033[0m'

clear

# 1. Info Sistem (Pastikan fastfetch sudah terinstall)
if command -v fastfetch &> /dev/null; then
    fastfetch --logo ~/.config/fastfetch/eiq_logo.txt --logo-type file
fi

# 2. Header
echo -e "${CYAN}====================================================${NC}"
echo -e "${CYAN}               E I Q   N E X U S                    ${NC}"
echo -e "${CYAN}       [ S Y S T E M   C O N T R O L ]              ${NC}"
echo -e "${CYAN}====================================================${NC}"
echo -e " Author : Suhendar (Master Key) | Version : 1.0.0"
echo -e " Status : ${GREEN}WAR LOCK ACTIVE${NC}              | Shell   : Bash"
echo -e "${CYAN}====================================================${NC}"

# 3. Menu
echo -e "${CYAN}[ M E N U ]${NC}"
echo -e " [01] Jalankan EIQ Ninja (Scanner)    [06] Cari Proxy (Auto)"
echo -e " [02] Jalankan EIQ 3.333 (Warfare)    [07] Jalankan War Lock"
echo -e " [03] Cek IP Publik (ifconfig)        [08] Install Proot (Linux)"
echo -e " [04] Eksekusi Bash Cepat             [09] Update System (pkg)"
echo -e " [05] Buka Chat UI (Rich)             [00] ${RED}Keluar (Exit)${NC}"
echo -e "${CYAN}====================================================${NC}"

# 4. Input
echo -n -e "${GREEN}PILIH > ${NC}"
read pilihan

# 5. Logika Eksekusi
case $pilihan in
    01|1) cd ~/neurox && proxychains4 python eiq_ninja.py ;;
    02|2) cd ~/neurox && proxychains4 python eiq_3333.py ;;
    03|3) curl -s ifconfig.me; echo "" ;;
    04|4) echo -n "Masukkan perintah Bash: "; read cmd; eval $cmd ;;
    05|5) cd ~/neurox && python eiq_ui.py ;;
    06|6) cd ~/neurox && python proxy_hunter.py ;;
    07|7) cd ~/neurox && python war_lock.py ;;
    08|8) pkg install proot-distro -y ;;
    09|9) pkg update && pkg upgrade -y ;;
    00|0|exit) echo "Keluar dari EIQ Nexus..."; exit ;;
    *) echo "Pilihan tidak valid." ;;

