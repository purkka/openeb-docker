# OpenEB Docker Setup

This project contains a Dockerfile for building the open-source project associated with [Metavision SDK](https://docs.prophesee.ai/stable/index.html) called [OpenEB](https://github.com/prophesee-ai/openeb) for event-based camera data handling. It builds OpenEB inside the container, and uses X11 socket sharing for the GUI. The setup has been tested on Wayland using xwayland-satellite.

The program assumes that the raw event camera data is located inside `openeb-docker/data`.

## Build

```bash
docker build -t openeb-dev docker/
```

## Run

```bash
docker run -it \
  -v ./python:/workspace/openeb-docker \
  -e QT_QPA_PLATFORM=xcb \
  -e DISPLAY=$DISPLAY \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  --device /dev/dri \
  openeb-dev
```

## Inside the Container

```bash
source /opt/venv/bin/activate
source /opt/openeb/build/utils/scripts/setup_env.sh
cd openeb-docker
uv sync --active
uv run --active scripts/play_raw.py data/your_data.raw
```

You can also pass arguments to `play_raw.py` as follows.

```bash
uv run --active scripts/play_raw.py data/your_data.raw --accumulation 5 --fps 60
```

## For Local Development and Scripting

```bash
uv venv
uv pip install . --group dev
```
