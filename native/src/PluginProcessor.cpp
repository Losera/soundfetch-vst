#include "PluginProcessor.h"

#include "PluginEditor.h"

SoundfetchProcessor::SoundfetchProcessor()
    : AudioProcessor(BusesProperties()
                         .withInput("Input", juce::AudioChannelSet::stereo(), true)
                         .withOutput("Output", juce::AudioChannelSet::stereo(), true)) {}

void SoundfetchProcessor::processBlock(juce::AudioBuffer<float>& buffer,
                                       juce::MidiBuffer&) {
  // The browser plugin is deliberately transparent. Network, disk, helper
  // lifecycle, and UI work must remain outside this real-time callback.
  juce::ScopedNoDenormals noDenormals;
  for (auto channel = getTotalNumInputChannels();
       channel < getTotalNumOutputChannels(); ++channel) {
    buffer.clear(channel, 0, buffer.getNumSamples());
  }
}

juce::AudioProcessorEditor* SoundfetchProcessor::createEditor() {
  return new SoundfetchEditor(*this);
}

juce::AudioProcessor* JUCE_CALLTYPE createPluginFilter() {
  return new SoundfetchProcessor();
}
