#!/usr/bin/env bash
set -e

echo "=== RSS Feeder – development stack installer ==="

# 1. Install Docker if missing
if ! command -v docker &> /dev/null; then
  echo "Installing Docker..."
  curl -fsSL https://get.docker.com | sudo sh
  sudo usermod -aG docker "$USER"          # add current user to docker group
  newgrp docker                            # activate group without logout
fi

# 2. Install Docker Compose plugin if missing
if ! docker compose version &> /dev/null; then
  echo "Installing Docker Compose plugin..."
  mkdir -p ~/.docker/cli-plugins
  curl -SL https://github.com/docker/compose/releases/latest/download/docker-compose-linux-x86_64 \
       -o ~/.docker/cli-plugins/docker-compose
  chmod +x ~/.docker/cli-plugins/docker-compose
fi

# 3. Install Python 3.12 (Ubuntu/Debian)
if ! command -v python3.12 &> /dev/null; then
  echo "Installing Python 3.12..."
  sudo apt update && sudo apt install -y software-properties-common
  sudo add-apt-repository ppa:deadsnakes/ppa -y
  sudo apt install -y python3.12 python3.12-venv python3.12-dev
fi

# 4. Install Poetry (official installer)
if ! command -v poetry &> /dev/null; then
  echo "Installing Poetry..."
  curl -sSL https://install.python-poetry.org | python3 -
  echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
  export PATH="$HOME/.local/bin:$PATH"
fi

# 5. Verify installations
echo ""
echo "✔ Docker:      $(docker --version)"
echo "✔ Compose:     $(docker compose version)"
echo "✔ Python:      $(python3.12 --version)"
echo "✔ Poetry:      $(poetry --version)"
echo ""

# 6. Activate docker group for current shell (no logout required)
if ! groups | grep -q docker; then
    echo "Activating docker group for current shell..."
    exec sg docker newgrp docker
fi

echo "All done – you can now run ./start.sh inside the project folder."