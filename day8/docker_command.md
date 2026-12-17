# Docker Complete Command Cheat Sheet

A practical, step-by-step reference covering every essential Docker command—from downloading and starting Docker to pulling images, creating and running containers, debugging, using Docker Compose, and cleaning up.

---

## 1. Download, Install & Start Docker

### Ubuntu Linux (Terminal / Bash)
```bash
# . Update packages and install prerequisites
sudo apt update
sudo apt install -y ca-certificates curl


#  Add Docker's official apt repository
echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.asc] https://download.docker.com/linux/ubuntu $(. /etc/os-release && echo "${UBUNTU_CODENAME:-$VERSION_CODENAME}") stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

#  Install Docker Engine, CLI, containerd, Buildx, and Compose plugin
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

#  Allow running docker commands without sudo (log out & back in after)
sudo usermod -aG docker $USER
newgrp docker
```

### Start / Stop / Check the Docker Service (Ubuntu)
```bash
sudo systemctl start docker     # Start Docker daemon
sudo systemctl enable docker    # Auto-start Docker on system boot
sudo systemctl status docker    # Check if Docker daemon is running
sudo systemctl stop docker      # Stop Docker daemon
```

### Windows (Docker Desktop)
1. Download and install **Docker Desktop for Windows** from `https://docs.docker.com/desktop/install/windows-install/` (keep **Use WSL 2** checked).
2. Open **Docker Desktop** from the Start menu and wait until the bottom status bar shows **Engine running**.

### Verify Installation (Ubuntu & Windows)
```bash
docker --version                # Check Docker CLI version
docker compose version          # Check Docker Compose plugin version
docker info                     # Show daemon, storage, and container summary
docker run hello-world          # Quick test: pulls and runs a test container
```

---

## 2. Images (Search, Pull, Build, List & Remove)

An **image** is a read-only template used to create containers.

| Command | Description |
| :--- | :--- |
| `docker search redis` | Search Docker Hub for images matching `redis`. |
| `docker pull redis:7-alpine` | Download an image from Docker Hub without starting a container. |
| `docker pull python:3.12-slim` | Pull a specific Python base image tag. |
| `docker images` *(or `docker image ls`)* | List all images cached locally on your machine. |
| `docker build -t my-api .` | Build an image named `my-api` from the `Dockerfile` in the current folder (`.`). |
| `docker build -t my-api:v1 -f Dockerfile .` | Build with a specific tag (`v1`) and Dockerfile path. |
| `docker build --no-cache -t my-api .` | Rebuild an image from scratch without using cached layers. |
| `docker image inspect my-api` | View detailed JSON metadata (layers, env vars, entrypoint). |
| `docker tag my-api:v1 username/my-api:v1` | Tag a local image for pushing to Docker Hub. |
| `docker login` | Log in to Docker Hub from the terminal. |
| `docker push username/my-api:v1` | Upload a tagged image to Docker Hub. |
| `docker rmi my-api` | Remove a local image (must not be used by any container). |
| `docker image prune -a` | Remove all unused images to free disk space. |

---

## 3. Create & Run Containers

A **container** is a running (or stopped) instance of an image.

### Creating vs. Running
* **`docker create`**: Creates a container from an image in a *Created* (stopped) state without starting it.
* **`docker run`**: Combines `docker pull` (if image missing) + `docker create` + `docker start` in one command.

```bash
# Step-by-step: create first, then start
docker create --name my-redis -p 6379:6379 redis:7-alpine
docker start my-redis

# All-in-one: pull (if missing), create, and run in the background (-d)
docker run -d --name my-redis -p 6379:6379 redis:7-alpine

# Run Redis with persistent volume and AOF enabled
docker run -d --name my-redis -p 6379:6379 -v redis_data:/data redis:7-alpine redis-server --appendonly yes

# Run a FastAPI container with port mapping and .env file
docker run -d --name my-api -p 8000:8000 --env-file .env my-api

# Run a FastAPI container with live code reload (Ubuntu Bash)
docker run -d --name my-api -p 8000:8000 -v $(pwd)/app:/app/app my-api uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# Run a temporary container that auto-deletes when stopped (--rm)
docker run --rm -it python:3.12-slim sh
```

### Common `docker run` Flags

| Flag | Meaning |
| :--- | :--- |
| `-d` | Detached mode (runs in the background and frees your terminal). |
| `--name <name>` | Assigns a readable name to the container. |
| `-p <host>:<container>` | Maps a port on your laptop to a port inside the container (e.g., `-p 8000:8000`). |
| `-v <vol_or_path>:<dest>` | Mounts a named volume or local folder inside the container for persistence or live reload. |
| `-e KEY=VALUE` | Passes a single environment variable into the container. |
| `--env-file .env` | Loads all environment variables from a `.env` file. |
| `-it` | Interactive terminal (`-i` keep stdin open, `-t` allocate TTY) for shell access. |
| `--rm` | Automatically removes the container when it stops. |
| `--restart unless-stopped` | Automatically restarts the container if it crashes or the host reboots. |

---

## 4. Manage, Inspect & Debug Containers

| Command | Description |
| :--- | :--- |
| `docker ps` | List **currently running** containers. |
| `docker ps -a` | List **all** containers (running, created, and stopped). |
| `docker start my-api` | Start an existing stopped or created container. |
| `docker stop my-api` | Gracefully stop a running container. |
| `docker restart my-api` | Restart a running or stopped container. |
| `docker kill my-api` | Force-stop a container immediately. |
| `docker logs my-api` | Print all console output (`stdout`/`stderr`) from the container. |
| `docker logs -f my-api` | Stream live logs continuously (`Ctrl+C` to exit). |
| `docker logs --tail 50 my-api` | Show only the last 50 log lines. |
| `docker exec -it my-api bash` | Open a Bash shell inside a running container. |
| `docker exec -it my-api sh` | Open a shell inside Alpine/minimal containers that lack Bash. |
| `docker exec -it my-redis redis-cli ping` | Run a single command inside a running container (prints `PONG`). |
| `docker stats` | Live CPU, RAM, and network usage for running containers. |
| `docker inspect my-api` | Inspect full container config (IP address, mounts, env vars, ports). |
| `docker cp my-api:/app/log.txt ./log.txt` | Copy a file out of a container to your local machine. |
| `docker rm my-api` | Delete a stopped container. |
| `docker rm -f my-api` | Force-stop and delete a running container. |

---

## 5. Volumes & Networks

```bash
# Volumes (persistent storage outside containers)
docker volume ls                    # List all volumes
docker volume create redis_data     # Create a named volume
docker volume inspect redis_data    # Inspect where data lives on host
docker volume rm redis_data         # Delete an unused volume

# Networks (container-to-container communication)
docker network ls                   # List all Docker networks
docker network create app-net       # Create a custom bridge network
docker network inspect app-net      # See containers attached to app-net
docker network rm app-net           # Remove an unused network
```

---

## 6. Docker Compose (Multi-Container Apps)

Use these commands inside the folder containing your `docker-compose.yaml` (or `docker-compose.yml`).

| Command | Description |
| :--- | :--- |
| `docker compose up` | Start all services in the foreground (logs attached). |
| `docker compose up -d` | Start all services in the background (detached). |
| `docker compose up -d --build` | Rebuild images after code changes and start all services. |
| `docker compose ps` | List containers managed by this Compose file. |
| `docker compose logs -f` | Stream live logs for all services. |
| `docker compose logs -f api` | Stream live logs for only the `api` service. |
| `docker compose exec api bash` | Open a shell inside the `api` service container. |
| `docker compose exec redis redis-cli ping` | Run `redis-cli ping` inside the `redis` service container. |
| `docker compose restart api` | Restart only the `api` service. |
| `docker compose stop` | Stop services without removing containers or networks. |
| `docker compose down` | Stop and remove Compose containers and networks (keeps volumes). |
| `docker compose down -v` | Stop and remove containers, networks, **and** named volumes (wipes DB/Redis data). |

---

## 7. Cleanup & Disk Management

```bash
docker system df                # Show disk space used by images, containers, and volumes
docker container prune          # Remove all stopped containers
docker image prune              # Remove dangling (untagged) images
docker volume prune             # Remove unused volumes (careful: deletes unattached data!)
docker system prune             # Clean up stopped containers, unused networks, and dangling images
docker system prune -a          # Aggressive cleanup: also removes all unused images
```

---

## 8. Quick Lifecycle Summary

```text
Install Docker  ──►  Start Daemon  ──►  Pull/Build Image  ──►  Create/Run Container  ──►  Inspect/Logs/Exec  ──►  Stop/Remove
(apt / Desktop)     (systemctl / app)  (docker pull/build)     (docker run -d -p)        (ps / logs / exec)     (stop / rm / down)
```