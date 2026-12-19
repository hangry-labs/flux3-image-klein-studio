#!/bin/sh
set -eu

revision=4aaf34b9868d73d60405e241e1f448428e38f941
git init -q
git remote add origin https://github.com/leejet/stable-diffusion.cpp.git
git fetch --depth=1 origin "$revision"
git checkout -q --detach FETCH_HEAD
test "$(git rev-parse HEAD)" = "$revision"
git submodule update --init --depth=1 ggml thirdparty/libwebp thirdparty/libwebm thirdparty/cutlass
cp /sd-server.CMakeLists.txt CMakeLists.txt

cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_C_COMPILER_LAUNCHER=ccache \
    -DCMAKE_CXX_COMPILER_LAUNCHER=ccache \
    -DSD_SERVER_BUILD_FRONTEND=OFF \
    -DOPENSSL_USE_STATIC_LIBS=TRUE \
    -DCMAKE_REQUIRE_FIND_PACKAGE_OpenSSL=TRUE \
    -DCMAKE_BUILD_WITH_INSTALL_RPATH=ON \
    '-DCMAKE_INSTALL_RPATH=$ORIGIN'
cmake --build build --parallel 6 --target sd-server

mkdir -p /sd-runtime /sd-notices
cp build/examples/server/sd-server /sd-runtime/
cp LICENSE /sd-notices/stable-diffusion.cpp-MIT.txt
cp ggml/LICENSE /sd-notices/ggml-MIT.txt
cp thirdparty/libwebm/LICENSE.TXT /sd-notices/libwebm.txt
cp thirdparty/libwebp/COPYING /sd-notices/libwebp.txt
cp thirdparty/libwebp/PATENTS /sd-notices/libwebp-PATENTS.txt
cp thirdparty/cutlass/LICENSE.txt /sd-notices/cutlass.txt
cp thirdparty/utf8proc/LICENSE.md /sd-notices/utf8proc.txt
cp thirdparty/LICENSE.darts_clone.txt /sd-notices/darts-clone.txt
cp src/core/cuda/sageattention/LICENSE /sd-notices/sageattention.txt
cp /usr/share/doc/libssl-dev/copyright /sd-notices/openssl.txt
