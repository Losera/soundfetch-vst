#include <juce_gui_extra/juce_gui_extra.h>

namespace {

class MainWindow final : public juce::DocumentWindow {
public:
  MainWindow()
      : DocumentWindow("Soundfetch", juce::Colours::black,
                       DocumentWindow::allButtons) {
    auto label = std::make_unique<juce::Label>();
    label->setText("Soundfetch companion foundation", juce::dontSendNotification);
    label->setJustificationType(juce::Justification::centred);
    setContentOwned(label.release(), true);
    centreWithSize(960, 640);
    setUsingNativeTitleBar(true);
    setVisible(true);
  }

  void closeButtonPressed() override {
    juce::JUCEApplication::getInstance()->systemRequestedQuit();
  }
};

class CompanionApplication final : public juce::JUCEApplication {
public:
  const juce::String getApplicationName() override { return "Soundfetch"; }
  const juce::String getApplicationVersion() override { return "0.1.0"; }

  void initialise(const juce::String&) override {
    window = std::make_unique<MainWindow>();
  }

  void shutdown() override { window.reset(); }

private:
  std::unique_ptr<MainWindow> window;
};

} // namespace

START_JUCE_APPLICATION(CompanionApplication)
