import torch
import torchaudio
from transformers import WhisperProcessor, WhisperForConditionalGeneration

processor = WhisperProcessor.from_pretrained("bangla-speech-processing/BanglaASR")
model = WhisperForConditionalGeneration.from_pretrained("bangla-speech-processing/BanglaASR")
model.eval()

model.config.forced_decoder_ids = processor.get_decoder_prompt_ids(language="bengali", task="transcribe")

def transcribe(audio_path: str) -> str:

    speech_array, sample_rate = torchaudio.load(audio_path)

    # Whisper expected sampling rate 16k
    if sample_rate != 16000:
        resampler = torchaudio.transforms.Resample(orig_freq=sample_rate, new_freq=16000)
        speech_array = resampler(speech_array)

    # Mono to squeeze
    input_features = processor(speech_array.squeeze().numpy(), sampling_rate=16000, return_tensors="pt").input_features

    # Generate
    with torch.no_grad():
        predicted_ids = model.generate(input_features)
    transcription = processor.batch_decode(predicted_ids, skip_special_tokens=True)[0]
    return transcription.strip()