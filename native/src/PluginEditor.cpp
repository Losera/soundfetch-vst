#include "PluginEditor.h"

#include "PluginProcessor.h"

SoundfetchEditor::SoundfetchEditor(SoundfetchProcessor& processor)
    : AudioProcessorEditor(processor) {
  status.setText("Open Soundfetch to browse and audition samples",
                 juce::dontSendNotification);
  status.setJustificationType(juce::Justification::centred);
  addAndMakeVisible(status);
  setSize(760, 520);
}

void SoundfetchEditor::resized() { status.setBounds(getLocalBounds().reduced(24)); }
