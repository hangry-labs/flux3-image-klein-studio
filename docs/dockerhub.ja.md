<p align="center"><img src="https://raw.githubusercontent.com/hangry-labs/flux3-image-klein-studio/main/assets/ui/header.webp" width="840" alt="Hangry Labs Image Studio"></p>

# Hangry Labs Image Studio

<p align="center"><a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.md">English</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.nb.md">Norsk bokmål</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.pl.md">Polski</a> · <strong>日本語</strong> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.zh.md">简体中文</a> · <a href="https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/dockerhub.es.md">Español</a></p>

FLUX.3 Image Klein を使って、ローカルで画像を生成・編集できます。ブラウザーの Studio、OpenAI 互換の画像 API、MCP に対応しています。

## クイックスタート

NVIDIA GPU を利用できる Docker が必要です。両方のバックエンドを RTX 5070 Ti（VRAM 16 GiB）で検証しています。既定は GGUF Q4 です。Nunchaku Lite NVFP4 には互換性のある Blackwell 環境が必要です。

Docker Hub で `latest` タグが公開されたら、次のコマンドで起動できます。 [Docker Hub のタグ](https://hub.docker.com/r/hangrylabs/flux3-image-klein-studio/tags) · [ソースからビルド](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/README.md#build-from-source)

```shell
docker run -d --name flux3-image-klein-studio --restart unless-stopped --gpus all --init -p 127.0.0.1:7861:7860 -v flux3_image_klein_studio_data:/app/persistent hangrylabs/flux3-image-klein-studio:latest
```

**http://localhost:7861/ja** を開きます。 初回の生成前にモデルの利用条件を確認してください。各バックエンドの初回利用時に、バージョンを固定したモデルファイルが永続ボリュームへダウンロードされます。`latest` と `latest_tiny` は同じコンテナーイメージを指します。 [モデルの利用条件](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md)

## 生成と編集

まずは 1024×1024、16 ステップで、被写体、背景、照明を指定します。 参照画像をアップロードするか、生成した画像を編集画面に送ります。変更内容を指示し、結果を参照画像と比較します。編集結果を次の編集の参照画像にできます。

画像と生成設定を残すには、生成前にギャラリーへの保存を選びます。未保存のプレビューは一時的です。PNG、可逆 WebP、JPEG でダウンロードできます。 システム画面でバックエンドと、モデルをメモリーに保持する時間を設定できます。VAE タイリングは既定でオフです。すべてのジョブ、または指定した解像度で有効にできます。VRAM 使用量を抑えられますが、色が変わることがあります。

## ファイルとメモリー

コンテナーを交換するときも、`flux3_image_klein_studio_data` を `/app/persistent` にマウントしてください。モデルファイルと設定が保持されます。`docker run` ではギャラリーの保存画像も同じボリュームに入ります。Compose では結果がローカルの `outputs/` に保存されます。

## アプリとエージェント

画像 API のパスは `/v1`、モデル名は `flux3-image-klein` です。MCP は `/mcp/` で利用できます。ブラウザーと API は同じ GPU キューを使います。 [HTTP と MCP の連携](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/agent-api.md)

## 利用条件とライセンス

画像はローカルで生成されます。Studio のコードは Apache-2.0 ライセンスです。モデルとサードパーティーのコンポーネントにはそれぞれの利用条件が適用されます。 [モデルの利用条件](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/licenses/models/README.md) · [サードパーティーの通知](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/THIRD_PARTY.md)

[プロジェクト概要](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/README.ja.md) · [基本操作ガイド](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/ja/README.md) · [ベンチマーク](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/benchmarks/BENCHMARKS.md) · [コンテナーのリリース](https://github.com/hangry-labs/flux3-image-klein-studio/blob/main/docs/RELEASING.md)
