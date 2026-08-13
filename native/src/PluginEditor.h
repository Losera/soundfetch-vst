#pragma once

#include <juce_audio_processors/juce_audio_processors.h>

class SoundfetchProcessor;

class SoundfetchEditor final : public juce::AudioProcessorEditor {
public:
  explicit SoundfetchEditor(SoundfetchProcessor&);
  void resized() override;

private:
  juce::Label status;
};
