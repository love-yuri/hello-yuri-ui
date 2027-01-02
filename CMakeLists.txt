cmake_minimum_required(VERSION 4.0)

# 禁用import std的dev提示
if(COMMAND cmake_diagnostic)
  cmake_diagnostic(SET CMD_EXPERIMENTAL IGNORE)
endif()

set(YURI_SOURCE_DIR "${CMAKE_CURRENT_SOURCE_DIR}/libs/yuri-ui")
include("${YURI_SOURCE_DIR}/cmake/toolchain.cmake")
include("${YURI_SOURCE_DIR}/cmake/cxx_modules.cmake")
include("${YURI_SOURCE_DIR}/cmake/yuri-ui-views.cmake")

project(hello-yuri-ui LANGUAGES CXX)

add_subdirectory("${YURI_SOURCE_DIR}" yuri-ui EXCLUDE_FROM_ALL)
if(NOT ANDROID AND NOT TARGET yuri-ui-preview)
  add_subdirectory("${YURI_SOURCE_DIR}/preview" preview EXCLUDE_FROM_ALL)
endif()

add_executable(hello-yuri-ui src/main.cpp)
file(GLOB_RECURSE app_modules CONFIGURE_DEPENDS "${CMAKE_CURRENT_SOURCE_DIR}/src/*.cppm")
list(FILTER app_modules EXCLUDE REGEX "/generated/")
target_sources(hello-yuri-ui PRIVATE
  FILE_SET CXX_MODULES TYPE CXX_MODULES
  BASE_DIRS "${CMAKE_CURRENT_SOURCE_DIR}/src"
  FILES ${app_modules}
)
target_link_libraries(hello-yuri-ui PRIVATE yuri_lib)
yuri_add_views(hello-yuri-ui
  FILES src/app.vue
  ROOT "${CMAKE_CURRENT_SOURCE_DIR}/src"
)
