#include <soundfetch/HelperEndpoint.h>

namespace soundfetch {

bool HelperEndpoint::isLoopback() const noexcept {
  return host == "127.0.0.1" || host == "::1" || host == "localhost";
}

juce::URL HelperEndpoint::urlFor(const juce::String& path) const {
  jassert(isLoopback());
  const auto normalized = path.startsWithChar('/') ? path : "/" + path;
  return juce::URL("http://" + host + ":" + juce::String(port) + normalized);
}

} // namespace soundfetch
