#!/usr/bin/env bash
# Ubuntu 24.04 LTS amd64, VM nova. Nao altera interfaces, firewall ou evidencias antigas.
set -euo pipefail
umask 022
[[ $EUID -eq 0 && $# -eq 1 ]] || { echo "Uso: sudo bash instalar_vm.sh /caminho/eduroam-imagens"; exit 2; }
HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
IMPORT="$(realpath -e -- "$1")"
BASE="/opt/eduroam-experiment/l3-radius-multivetor/v5"
LAB_USER="${SUDO_USER:-}"
[[ -n "$LAB_USER" && "$LAB_USER" != root ]] || { echo "Execute com sudo a partir do usuario que administrara a VM."; exit 1; }
id "$LAB_USER" >/dev/null
. /etc/os-release
[[ "$ID" == ubuntu && "$VERSION_ID" == 24.04 && "$(dpkg --print-architecture)" == amd64 ]] || {
  echo "Instalador homologado apenas sintaticamente para Ubuntu 24.04 LTS amd64; detectado $PRETTY_NAME/$(dpkg --print-architecture)."; exit 1;
}
[[ ! -e "$BASE/resultados_l3_radius_multivetor_v5" ]] || { echo "Resultados existentes; nao instalar sobre campanha."; exit 1; }
if command -v docker >/dev/null && docker info >/dev/null 2>&1; then
  [[ -z "$(docker ps -q)" ]] || { echo "Docker possui containers ativos. Use VM dedicada."; exit 1; }
fi
(cd "$IMPORT" && sha256sum -c SHA256SUMS)
(cd "$HERE" && sha256sum -c V5_SHA256SUMS)
FREE_KB="$(df -Pk / | awk 'NR==2 {print $4}')"
[[ "$FREE_KB" -ge 31457280 ]] || { echo "Necessarios pelo menos 30 GiB disponiveis para instalacao inicial. Mais espaco recomendado para coleta."; exit 1; }
export DEBIAN_FRONTEND=noninteractive
export NEEDRESTART_MODE=a
LOG="/var/log/eduroam-vm-setup-$(date +%Y%m%d-%H%M%S).log"
exec > >(tee -a "$LOG") 2>&1
trap 'echo "INSTALACAO=FAIL linha=$LINENO; log=$LOG"' ERR
echo "===== Pacotes de base ====="
echo 'wireshark-common wireshark-common/install-setuid boolean true' | debconf-set-selections
apt-get update
apt-get install -y ca-certificates curl gnupg software-properties-common apt-transport-https debconf-utils \
  python3 python3-pip python3-venv python3-numpy python3-scipy python3-pandas python3-matplotlib \
  openssh-server rsync unzip zip gzip xz-utils jq git iproute2 iputils-ping util-linux \
  nftables iptables tcpdump tshark dnsutils ethtool net-tools iperf3 freeradius-utils \
  sysstat procps lsof htop build-essential
echo "===== Interface grafica leve e GNS3 ====="
# Preselecoes padrao dos pacotes para uso por usuario do laboratorio.
echo 'ubridge ubridge/ubridge-non-superuser boolean true' | debconf-set-selections
echo 'lightdm shared/default-x-display-manager select lightdm' | debconf-set-selections
add-apt-repository -y ppa:gns3/ppa
apt-get update
apt-get install -y xfce4 xfce4-terminal lightdm dbus-x11 xorg \
  gns3-gui gns3-server dynamips vpcs ubridge wireshark qemu-system-x86 qemu-utils libvirt-daemon-system
echo "===== Docker ====="
# Usa Docker empacotado pelo Ubuntu. Nao substitui uma instalacao existente.
if ! command -v docker >/dev/null; then apt-get install -y docker.io; fi
systemctl enable --now docker
systemctl enable --now ssh
docker info >/dev/null
[[ -z "$(docker ps -q)" ]] || { echo "Containers ativos apos instalacao; interrompendo."; exit 1; }
# Usuario de laboratorio com sudo ja autorizado. Grupo docker equivale a root.
for g in ubridge libvirt kvm wireshark docker; do
  if getent group "$g" >/dev/null; then usermod -aG "$g" "$LAB_USER"; fi
done
# Desktop instalado, mas inicializacao em modo texto para evitar interferencia nos testes.
systemctl set-default multi-user.target
timedatectl status || true
echo "===== Importacao das imagens originais ====="
# Nao sobrescrever tags preexistentes de ID diferente.
while IFS=$'\t' read -r image id_expected; do
  [[ "$image" == eduroam-*:* && "$id_expected" =~ ^sha256:[a-f0-9]{64}$ ]] || { echo "Inventario invalido"; exit 1; }
  current="$(docker image inspect --format '{{.Id}}' "$image" 2>/dev/null || true)"
  [[ -z "$current" || "$current" == "$id_expected" ]] || { echo "Imagem divergente: $image"; exit 1; }
done < "$IMPORT/imagens.tsv"
docker image load -i "$IMPORT/docker-images.tar.gz"
while IFS=$'\t' read -r image id_expected; do
  [[ "$(docker image inspect --format '{{.Id}}' "$image")" == "$id_expected" ]] || { echo "ID divergente: $image"; exit 1; }
done < "$IMPORT/imagens.tsv"
echo "IMAGENS_ORIGINAIS=PASS"
echo "===== Controlador V5 congelado ====="
install -d -m 0755 "$BASE"
for path in "$HERE"/v5/*; do
  [[ -f "$path" ]] || continue
  file="$BASE/$(basename "$path")"
  if [[ -e "$file" ]]; then cmp -s "$path" "$file" || { echo "Arquivo divergente: $file"; exit 1; }
  else install -m 0644 "$path" "$file"; fi
done
install -m 0755 "$HERE/auditar_vm.sh" "$BASE/auditar_vm.sh"
install -m 0755 "$HERE/iniciar_campanha.sh" "$BASE/iniciar_campanha.sh"
install -m 0644 "$HERE/auditoria_v5.py" "$BASE/auditoria_v5.py"
cd "$BASE"
python3 -m py_compile campanha_l3_radius_v5.py
python3 -m unittest -v
python3 campanha_l3_radius_v5.py --plan
python3 - <<'PY'
import campanha_l3_radius_v5 as c
c.ROOT.mkdir(exist_ok=False)
try:
    print("PREFLIGHT_HOST:", c.preflight())
finally:
    c.ROOT.rmdir()
PY
echo "===== Inventario da nova VM ====="
{
  date --iso-8601=seconds
  cat /etc/os-release; uname -a; nproc; lscpu; free -h; df -h /
  docker version; docker image ls; gns3server --version
  timedatectl status || true
  sha256sum campanha_l3_radius_v5.py
} > "$BASE/inventario_nova_vm.txt"
echo "INSTALACAO=PASS"
echo "Log: $LOG"
echo "GUI opcional: sudo systemctl start lightdm (nao durante coleta)"
echo "O controlador ainda NAO iniciou a campanha; reinicie/relogue antes de rodar."
