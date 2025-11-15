# OpenEB Docker for evio Development

- [OpenEB](https://github.com/prophesee-ai/openeb)
- [evio](https://github.com/ahtihelminen/evio)

## Build

```bash
docker build -t openeb-dev .
```

## Run

Replace path to evio. Tested on Wayland.

```bash
docker run -it \
  -v /path/to/evio:/workspace/evio \
  -e QT_QPA_PLATFORM=xcb \
  -e DISPLAY=$DISPLAY \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  --device /dev/dri \
  openeb-devdocker run -it --rm \
```
