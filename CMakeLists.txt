cmake_minimum_required(VERSION 3.25)

project(SoundfetchVST VERSION 0.1.0 LANGUAGES C CXX)

option(SOUNDFETCH_VST_FETCH_JUCE "Download the pinned JUCE source" OFF)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

if(SOUNDFETCH_VST_FETCH_JUCE)
  include(FetchContent)
  FetchContent_Declare(
    JUCE
    GIT_REPOSITORY https://github.com/juce-framework/JUCE.git
    GIT_TAG 8.0.10
    GIT_SHALLOW TRUE
  )
  FetchContent_MakeAvailable(JUCE)
else()
  find_package(JUCE 8.0 CONFIG REQUIRED)
endif()

add_library(soundfetch_native_common STATIC
  native/src/HelperEndpoint.cpp
)
target_include_directories(soundfetch_native_common PUBLIC native/include)
target_link_libraries(soundfetch_native_common PUBLIC juce::juce_core)
target_compile_definitions(soundfetch_native_common PUBLIC
  JUCE_USE_CURL=0
)

if(APPLE OR WIN32)
  set(SOUNDFETCH_VST_WEB_BROWSER 1)
else()
  set(SOUNDFETCH_VST_WEB_BROWSER 0)
endif()

juce_add_gui_app(SoundfetchCompanion
  PRODUCT_NAME "Soundfetch"
  COMPANY_NAME "Losera"
)
target_sources(SoundfetchCompanion PRIVATE native/src/CompanionMain.cpp)
target_link_libraries(SoundfetchCompanion PRIVATE
  soundfetch_native_common
  juce::juce_gui_extra
)
target_compile_definitions(SoundfetchCompanion PRIVATE
  JUCE_WEB_BROWSER=${SOUNDFETCH_VST_WEB_BROWSER}
)

juce_add_plugin(SoundfetchPlugin
  COMPANY_NAME "Losera"
  PLUGIN_MANUFACTURER_CODE Lsra
  PLUGIN_CODE Sfbr
  FORMATS VST3 AU
  PRODUCT_NAME "Soundfetch Browser"
  IS_SYNTH FALSE
  NEEDS_MIDI_INPUT FALSE
  NEEDS_MIDI_OUTPUT FALSE
  IS_MIDI_EFFECT FALSE
  COPY_PLUGIN_AFTER_BUILD FALSE
)
target_sources(SoundfetchPlugin PRIVATE
  native/src/PluginEditor.cpp
  native/src/PluginProcessor.cpp
)
target_link_libraries(SoundfetchPlugin PRIVATE
  soundfetch_native_common
  juce::juce_audio_utils
  juce::juce_gui_extra
)
target_compile_definitions(SoundfetchPlugin PRIVATE
  JUCE_VST3_CAN_REPLACE_VST2=0
  JUCE_WEB_BROWSER=${SOUNDFETCH_VST_WEB_BROWSER}
)

include(CTest)
if(BUILD_TESTING)
  juce_add_console_app(soundfetch_native_tests PRODUCT_NAME "Native Tests")
  target_sources(soundfetch_native_tests PRIVATE native/tests/HelperEndpointTest.cpp)
  target_link_libraries(soundfetch_native_tests PRIVATE
    soundfetch_native_common
    juce::juce_core
  )
  add_test(NAME native_endpoint COMMAND soundfetch_native_tests)
endif()
