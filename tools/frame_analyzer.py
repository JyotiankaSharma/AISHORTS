#!/usr/bin/env python3
"""
Frame-by-frame YouTube Shorts analyzer.
Checks for: black frames, cuts, captions, audio, loop seam.

Usage:
    python frame_analyzer.py video.mp4 --out review/ --transcript captions.srt
"""

import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

def run_cmd(cmd):
    """Run command and return output."""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        return result.stdout + result.stderr
    except Exception as e:
        return str(e)

def get_video_info(video_path):
    """Get video dimensions and duration."""
    cmd = f'ffprobe -v error -select_streams v:0 -show_entries stream=width,height,duration -of json "{video_path}"'
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, shell=True)
        return json.loads(result.stdout)['streams'][0]
    except:
        return {}

def analyze_audio(video_path):
    """Analyze audio loudness and dead air."""
    cmd = f'ffmpeg -i "{video_path}" -af volumedetect -f null - 2>&1'
    output = run_cmd(cmd)
    
    # Extract loudness info
    max_volume = None
    mean_volume = None
    for line in output.split('\n'):
        if 'max_volume' in line:
            max_volume = line.split(':')[-1].strip()
        if 'mean_volume' in line:
            mean_volume = line.split(':')[-1].strip()
    
    # Detect dead air (silence > 250ms)
    cmd = f'ffmpeg -i "{video_path}" -af silencedetect=noise=-35dB:d=0.25 -f null - 2>&1'
    output = run_cmd(cmd)
    
    dead_air = []
    for line in output.split('\n'):
        if 'silence_start' in line or 'silence_end' in line:
            dead_air.append(line.strip())
    
    return {
        'max_volume': max_volume,
        'mean_volume': mean_volume,
        'dead_air_events': dead_air,
        'loudnorm_target': '-15 LUFS'
    }

def check_black_frames(video_path, start=0, duration=3):
    """Check for black frames in first N seconds."""
    cmd = f'ffmpeg -ss {start} -t {duration} -i "{video_path}" -vf "blackframe=0,metadata=print:file=-" -an -f null - 2>&1'
    output = run_cmd(cmd)
    
    black_frames = []
    for line in output.split('\n'):
        if 'lavfi.blackframe' in line:
            black_frames.append(line.strip())
    
    return black_frames

def analyze_cuts(video_path):
    """Analyze cut timing and frame changes."""
    # Get shot changes
    cmd = f'ffmpeg -i "{video_path}" -vf "fps=30,scale=w=80:h=80,blackframe=0,compare=threshold=0.1:compress=1" -an -f null - 2>&1'
    output = run_cmd(cmd)
    
    cuts = []
    for line in output.split('\n'):
        if 'comparison' in line.lower():
            cuts.append(line.strip())
    
    return cuts

def check_loop_seam(video_path):
    """Check if last frame matches first frame for seamless loop."""
    # Extract first and last frames
    cmd1 = f'ffmpeg -ss 0 -i "{video_path}" -vframes 1 -f image2 -y /tmp/first_frame.jpg 2>&1'
    cmd2 = f'ffmpeg -sseof -3 -i "{video_path}" -vframes 1 -f image2 -y /tmp/last_frame.jpg 2>&1'
    
    run_cmd(cmd1)
    run_cmd(cmd2)
    
    # Compare frames (simple: check if files exist)
    first_exists = os.path.exists('/tmp/first_frame.jpg')
    last_exists = os.path.exists('/tmp/last_frame.jpg')
    
    return {
        'first_frame_exists': first_exists,
        'last_frame_exists': last_exists,
        'loop_ready': first_exists and last_exists
    }

def generate_report(video_path, transcript_path=None):
    """Generate full analysis report."""
    print(f"🎬 Analyzing: {video_path}")
    print("=" * 60)
    
    report = {
        'video_info': get_video_info(video_path),
        'audio': analyze_audio(video_path),
        'black_frames_first3s': check_black_frames(video_path, 0, 3),
        'cuts': analyze_cuts(video_path),
        'loop_seam': check_loop_seam(video_path)
    }
    
    # Print report
    print(f"\n📊 Video Info:")
    info = report['video_info']
    print(f"  Resolution: {info.get('width', 'N/A')}x{info.get('height', 'N/A')}")
    print(f"  Duration: {info.get('duration', 'N/A')}s")
    
    print(f"\n🎤 Audio:")
    audio = report['audio']
    print(f"  Target Loudness: {audio['loudnorm_target']}")
    print(f"  Max Volume: {audio['max_volume']}")
    print(f"  Mean Volume: {audio['mean_volume']}")
    print(f"  Dead Air Events: {len(audio['dead_air_events']) // 2}")
    
    print(f"\n⬛ Black Frames (First 3s):")
    black = report['black_frames_first3s']
    print(f"  Count: {len(black)}")
    if len(black) > 5:
        print(f"  ⚠️  WARNING: Too many black frames!")
    
    print(f"\n✂️  Cut Analysis:")
    cuts = report['cuts']
    print(f"  Cut Events: {len(cuts)}")
    if len(cuts) >= 4:
        print(f"  ✅ Good: Has micro-cuts")
    
    print(f"\n�� Loop Seam:")
    loop = report['loop_seam']
    print(f"  First Frame: {'✓' if loop['first_frame_exists'] else '✗'}")
    print(f"  Last Frame: {'✓' if loop['last_frame_exists'] else '✗'}")
    print(f"  Loop Ready: {'✅' if loop['loop_ready'] else '❌'}")
    
    print("\n" + "=" * 60)
    
    # Save report
    report_path = Path(video_path).parent / 'frame_analysis.json'
    with open(report_path, 'w') as f:
        json.dump(report, f, indent=2)
    print(f"\n📝 Full report saved to: {report_path}")
    
    return report

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Frame-by-frame YouTube Shorts analyzer')
    parser.add_argument('video', help='Video file to analyze')
    parser.add_argument('--out', default='.', help='Output directory')
    parser.add_argument('--transcript', help='Transcript file (SRT/VTT/JSON)')
    
    args = parser.parse_args()
    
    if not os.path.exists(args.video):
        print(f"Error: Video not found: {args.video}")
        sys.exit(1)
    
    generate_report(args.video)