FROM ubuntu:22.04

ENV DEBIAN_FRONTEND=noninteractive

# following installation guide from https://github.com/prophesee-ai/openeb

RUN apt update \
  && apt -y install apt-utils build-essential software-properties-common  \wget unzip curl git cmake \
  && apt -y install libopencv-dev libboost-all-dev libusb-1.0-0-dev libprotobuf-dev protobuf-compiler libeigen3-dev libceres-dev \
  && apt -y install libhdf5-dev hdf5-tools libglew-dev libglfw3-dev libcanberra-gtk-module ffmpeg \
  && apt -y install python3.10-venv \
  && apt -y install --no-install-recommends pybind11-dev \
  && rm -rf /var/lib/apt/lists/*

# additional GUI/X11 libraries required by OpenEB/OpenCV
RUN apt update \
  && apt -y install --no-install-recommends libx11-xcb1 libxcb-icccm4 libxcb-image0 libxcb-keysyms1 libxcb-randr0 libxcb-render-util0 libxcb-xinerama0 libxkbcommon-x11-0 libglu1-mesa libxrender1 libxext6 libsm6 libxi6 \
  && rm -rf /var/lib/apt/lists/*

ENV VENV_DIR=/opt/venv
RUN python3 -m venv ${VENV_DIR} --system-site-packages
ENV PATH="${VENV_DIR}/bin:${PATH}"

RUN pip install --upgrade pip
RUN pip install uv

ARG OPENB=/opt/openeb
ARG OPENEB_VERSION="4.6.2"
RUN git clone --depth 1 --branch ${OPENEB_VERSION} https://github.com/prophesee-ai/openeb.git ${OPENB}

WORKDIR ${OPENB}
RUN mkdir build && cd build && \
  cmake .. -DCMAKE_BUILD_TYPE=Release -DPYTHON3_EXECUTABLE=${VENV_DIR}/bin/python -DBUILD_TESTING=OFF && \
  cmake --build . -- -j$(nproc) && \
  cmake --build . --target install

RUN echo "source /opt/openeb/build/utils/scripts/setup_env.sh" >> /etc/profile.d/openeb.sh

RUN ${VENV_DIR}/bin/python -m pip install "numba==0.56.3" "profilehooks==1.12.0" "pytorch_lightning==1.8.6" "tqdm==4.63.0" "kornia==0.6.8" "h5py==3.15.1"

WORKDIR /workspace

ENV QT_QPA_PLATFORM=wayland
ENV OPENCV_VIDEOIO_PRIORITY_MSMF=0

ENV DISPLAY=:0

CMD ["bash"]
