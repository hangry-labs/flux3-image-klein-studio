# Hangry Labs Image Studio · ドキュメント

<p align="center"><a href="../README.md">English</a> · <a href="../nb/README.md">Norsk bokmål</a> · <a href="../pl/README.md">Polski</a> · <strong>日本語</strong> · <a href="../zh/README.md">简体中文</a> · <a href="../es/README.md">Español</a></p>

このガイドでは基本操作を説明します。API の詳細、測定結果、公開手順は英語の技術ドキュメントをご覧ください。

[プロジェクト概要](../../README.ja.md) · [Docker Hub ガイド](../dockerhub.ja.md)

## 生成と編集

まずは 1024×1024、4 ステップで、被写体、背景、照明を指定します。

参照画像をアップロードするか、生成した画像を編集画面に送ります。変更内容を指示し、結果を参照画像と比較します。編集結果を次の編集の参照画像にできます。

画像と生成設定を残すには、生成前にギャラリーへの保存を選びます。未保存のプレビューは一時的です。PNG、可逆 WebP、JPEG でダウンロードできます。

システム画面でバックエンドと、モデルをメモリーに保持する時間を設定できます。VAE タイリングは既定でオフです。すべてのジョブ、または指定した解像度で有効にできます。VRAM 使用量を抑えられますが、色が変わることがあります。

## ファイルとメモリー

コンテナーを交換するときも、`flux3_image_klein_studio_data` を `/app/persistent` にマウントしてください。モデルファイルと設定が保持されます。`docker run` ではギャラリーの保存画像も同じボリュームに入ります。Compose では結果がローカルの `outputs/` に保存されます。

## アプリとエージェント

画像 API のパスは `/v1`、モデル名は `flux3-image-klein` です。MCP は `/mcp/` で利用できます。ブラウザーと API は同じ GPU キューを使います。 [HTTP と MCP の連携](../agent-api.md)

## 英語の技術ドキュメント

- [ブラウザー版 Studio](../studio.md)
- [HTTP と MCP の連携](../agent-api.md)
- [ベンチマーク](../benchmarks.md)
- [コンテナーのリリース](../RELEASING.md)

## 利用条件とライセンス

画像はローカルで生成されます。Studio のコードは Apache-2.0 ライセンスです。モデルとサードパーティーのコンポーネントにはそれぞれの利用条件が適用されます。 [モデルの利用条件](../../licenses/models/README.md) · [サードパーティーの通知](../../THIRD_PARTY.md)
