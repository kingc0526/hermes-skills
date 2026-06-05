#!/usr/bin/env python3
"""
ISRP Image Slicer for kan-tu-shuo-hua skill.

Slices a tall/long screenshot into overlapping segments, resized for
vision_analyze compatibility. Outputs to a temp directory.

Usage (from hermes):
    python3 scripts/slice_isrp.py <input> [options]

Options:
    --segments N       Number of segments (default: 10)
    --overlap RATIO    Overlap ratio between segments (default: 0.15)
    --max-height PX    Resize segments taller than this (default: 2400, 0=no resize)
    --outdir DIR       Output directory (default: <input_dir>/slices_isrp)
    --format FMT       Output format (default: png, choices: png, jpg)

Example:
    python3 /path/to/slice_isrp.py /tmp/hermes_photos/screenshot.jpeg --segments 12 --max-height 2400
"""

import argparse
import os
import sys
from PIL import Image


def slice_image(src_path, segments=10, overlap_ratio=0.15,
                max_height=2400, outdir=None, output_format='png'):
    img = Image.open(src_path)
    w, h = img.size

    if outdir is None:
        outdir = os.path.join(os.path.dirname(os.path.abspath(src_path)), 'slices_isrp')
    os.makedirs(outdir, exist_ok=True)

    seg_h = h // segments
    overlap = int(seg_h * overlap_ratio) if overlap_ratio > 0 else 0

    print(f"ISRP Slice Plan: {w}x{h} → {segments} segments")
    print(f"  Segment base height: {seg_h}px")
    print(f"  Overlap: {overlap}px ({overlap_ratio*100:.0f}%)")
    print(f"  Resize cap: {'none' if max_height == 0 else f'{max_height}px'}")
    print()

    ext = 'png' if output_format == 'png' else 'jpg'
    output_files = []

    for i in range(segments):
        y_start = max(0, i * seg_h - (overlap if i > 0 else 0))
        y_end = min(h, (i + 1) * seg_h + (overlap if i < segments - 1 else 0))
        actual_h = y_end - y_start

        crop = img.crop((0, y_start, w, y_end))

        # Resize if needed
        if max_height > 0 and actual_h > max_height:
            new_h = max_height
            new_w = int(w * new_h / actual_h)
            crop = crop.resize((new_w, new_h), Image.LANCZOS)

        out_path = os.path.join(outdir, f'seg_{i:02d}.{ext}')
        crop.save(out_path)
        output_files.append(out_path)

        final_size = crop.size
        print(f"  seg_{i:02d}: y={y_start}-{y_end} ({actual_h}px) → {final_size[0]}x{final_size[1]} → {out_path}")

    print(f"\nDone. {len(output_files)} segments → {outdir}")
    return output_files


def main():
    parser = argparse.ArgumentParser(description='ISRP: slice tall images for vision analysis')
    parser.add_argument('input', help='Input image path')
    parser.add_argument('--segments', type=int, default=10, help='Number of segments')
    parser.add_argument('--overlap', type=float, default=0.15, help='Overlap ratio (0.0-0.5)')
    parser.add_argument('--max-height', type=int, default=2400, help='Max height in px (0=no resize)')
    parser.add_argument('--outdir', help='Output directory')
    parser.add_argument('--format', choices=['png', 'jpg'], default='png', help='Output format')
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"Error: input not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    slice_image(
        src_path=args.input,
        segments=args.segments,
        overlap_ratio=args.overlap,
        max_height=args.max_height,
        outdir=args.outdir,
        output_format=args.format,
    )


if __name__ == '__main__':
    main()
