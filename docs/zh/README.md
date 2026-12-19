# Hangry Labs Image Studio · 文档

<p align="center"><a href="../README.md">English</a> · <a href="../nb/README.md">Norsk bokmål</a> · <a href="../pl/README.md">Polski</a> · <a href="../ja/README.md">日本語</a> · <strong>简体中文</strong> · <a href="../es/README.md">Español</a></p>

本指南介绍常用操作。API 细节、测量结果和发布流程请参阅英文技术文档。

[项目概览](../../README.zh.md) · [Docker Hub 指南](../dockerhub.zh.md)

## 生成和编辑

建议从 1024×1024 和 4 步开始。描述主体、环境和光线。

上传参考图，或将生成结果发送到编辑页。描述需要的改动，将结果与参考图对照，再用结果作为下一轮编辑的参考。

如需保留图像和生成参数，请在生成前选择保存到图库。未保存的预览是临时的。支持下载 PNG、无损 WebP 和 JPEG。

在系统页选择后端并设置模型的空闲卸载时间。VAE 分块默认关闭，可为所有任务或指定分辨率启用。分块可降低显存占用，也可能改变颜色。

## 文件和显存

更换容器时，请保留挂载在 `/app/persistent` 的 `flux3_image_klein_studio_data` 卷。该卷保留模型文件和设置。使用 `docker run` 时，保存到图库的图像也在该卷中。Compose 将结果写入本地 `outputs/` 目录。

## 应用与智能体

图像 API 路径为 `/v1`，模型名称为 `flux3-image-klein`。MCP 路径为 `/mcp/`。浏览器与 API 共用同一个 GPU 队列。 [HTTP 与 MCP 集成](../agent-api.md)

## 英文技术文档

- [浏览器版 Studio](../studio.md)
- [HTTP 与 MCP 集成](../agent-api.md)
- [基准测试](../benchmarks.md)
- [容器发布](../RELEASING.md)

## 使用条款和许可证

图像在本地生成。Studio 代码采用 Apache-2.0 许可证。模型和第三方组件各自适用相应条款。 [模型使用条款](../../licenses/models/README.md) · [第三方声明](../../THIRD_PARTY.md)
