#pragma once

#include <juce_core/juce_core.h>

namespace soundfetch {

struct HelperEndpoint {
  juce::String host { "127.0.0.1" };
  int port { 37373 };

  [[nodiscard]] bool isLoopback() const noexcept;
  [[nodiscard]] juce::URL urlFor(const juce::String& path) const;
};

} // namespace soundfetch
