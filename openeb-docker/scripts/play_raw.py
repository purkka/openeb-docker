import argparse  # noqa: INP001

import cv2
import numpy as np

from metavision_core.event_io.raw_reader import RawReader
from metavision_sdk_core import PeriodicFrameGenerationAlgorithm, ColorPalette


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("raw", help="Path to .raw file")
    parser.add_argument(
        "--accumulation", type=float, default=10.0,
        help="Accumulation window (in ms) for frame integration"
    )
    parser.add_argument(
        "--fps", type=float, default=30.0,
        help="Frame generation rate (frames per second)"
    )
    args = parser.parse_args()

    reader = RawReader(args.raw)
    height, width = reader.get_size()

    accumulation_time_us = int(args.accumulation * 1000)

    frame_gen = PeriodicFrameGenerationAlgorithm(
        sensor_width=width,
        sensor_height=height,
        accumulation_time_us=accumulation_time_us,
        fps=args.fps,
        palette=ColorPalette.CoolWarm
    )

    cv2.namedWindow("Event Windows", cv2.WINDOW_NORMAL)

    frame = np.zeros((height, width, 3), dtype=np.uint8)

    while not reader.is_done():
        events = reader.load_delta_t(accumulation_time_us)
        if len(events) == 0:
            continue

        frame_gen.process_events(events)
        frame_gen.force_generate()
        frame_gen.generate_frame(events, frame, accumulation_time_us)

        cv2.imshow("Event Windows", frame)
        if (cv2.waitKey(1) & 0xFF) in (27, ord("q")):
            break

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
