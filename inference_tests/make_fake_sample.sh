#!/bin/bash
cd "$(dirname "$0")"
say -o samples/fake/tts_fake.aiff "Please verify my identity so I can access my account."
afconvert -f WAVE -d LEI16@16000 samples/fake/tts_fake.aiff samples/fake/tts_fake.wav
rm samples/fake/tts_fake.aiff
echo "Created samples/fake/tts_fake.wav"
