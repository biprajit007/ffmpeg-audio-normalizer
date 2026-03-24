#!/usr/bin/env python3
"""Normalize audio with loudnorm or RMS-like volume adjustments."""
import argparse, shutil, subprocess

def require(x):
    if shutil.which(x) is None: raise SystemExit(f'Missing required binary: {x}')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('input'); p.add_argument('output'); p.add_argument('--mode',choices=['loudnorm','rms'],default='loudnorm'); p.add_argument('--dry-run',action='store_true')
    a=p.parse_args(); require('ffmpeg')
    af='loudnorm=I=-16:LRA=11:TP=-1.5' if a.mode=='loudnorm' else 'volume=1.5'
    cmd=['ffmpeg','-y','-i',a.input,'-af',af,'-c:v','copy',a.output]
    print(' '.join(cmd))
    if not a.dry_run: subprocess.check_call(cmd)
if __name__ == '__main__': main()
