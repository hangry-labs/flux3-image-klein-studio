<p align="center"><img src="https://raw.githubusercontent.com/hangry-labs/flux3-image-klein-studio/main/assets/ui/header.webp" width="840" alt="Hangry Labs Image Studio"></p>

# Hangry Labs Image Studio

<p align="center"><a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.md">English</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.nb.md">Norsk bokmål</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.pl.md">Polski</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.ja.md">日本語</a> · <strong>简体中文</strong> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.es.md">Español</a></p>

使用 FLUX.3 Image Klein 在本地生成和编辑图像。可通过浏览器中的 Studio、兼容 OpenAI 的图像 API 或 MCP 使用。

## 快速开始

需要支持 NVIDIA GPU 的 Docker。两种后端均在配备 16 GiB 显存的 RTX 5070 Ti 上测试过。默认使用 GGUF Q4。Nunchaku Lite NVFP4 需要兼容的 Blackwell 环境。

Docker Hub 提供 `latest` 标签后，运行以下命令启动 Studio。 [Docker Hub 标签](https://hub.docker.com/r/hangrylabs/flux3-image-klein-studio/tags) · [从源代码构建](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/README.md#build-from-source)

```shell
docker run -d --name flux3-image-klein-studio --restart unless-stopped --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest
```

打开 **http://localhost:7861/zh**。 首次生成前，请查看模型使用条款。首次使用某个后端时，程序会将固定版本的模型文件下载到持久卷。`latest` 和 `latest_tiny` 指向同一个容器镜像。 [模型使用条款](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md)

## 生成和编辑

建议从 1024×1024 和 16 步开始。描述主体、环境和光线。 上传参考图，或将生成结果发送到编辑页。描述需要的改动，将结果与参考图对照，再用结果作为下一轮编辑的参考。

如需保留图像和生成参数，请在生成前选择保存到图库。未保存的预览是临时的。支持下载 PNG、无损 WebP 和 JPEG。 在系统页选择后端并设置模型的空闲卸载时间。VAE 分块默认关闭，可为所有任务或指定分辨率启用。分块可降低显存占用，也可能改变颜色。

## 文件和显存

更换容器时，请保留挂载在 `/app/persistent` 的 `flux3_image_klein_studio_data` 卷。该卷保留模型文件和设置。使用 `docker run` 时，保存到图库的图像也在该卷中。Compose 将结果写入本地 `outputs/` 目录。

## 应用与智能体

图像 API 路径为 `/v1`，模型名称为 `flux3-image-klein`。MCP 路径为 `/mcp/`。浏览器与 API 共用同一个 GPU 队列。 [HTTP 与 MCP 集成](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/agent-api.md)

## 使用条款和许可证

图像在本地生成。Studio 代码采用 Apache-2.0 许可证。模型和第三方组件各自适用相应条款。 [模型使用条款](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md) · [第三方声明](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/THIRD_PARTY.md)

[项目概览](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/README.zh.md) · [简明使用指南](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/zh/README.md) · [基准测试](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/benchmarks/BENCHMARKS.md) · [容器发布](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/RELEASING.md)
