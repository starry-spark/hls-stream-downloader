# HLS / DASH 流媒体下载与音视频合成工具

> 个人练手项目 · 2025.06 · 独立开发

## 功能

- 解析 HTTP Live Streaming（HLS）的 `m3u8` 播放列表
- 提取加密密钥地址（`URI`）与初始向量（`IV`）
- AES-128-CBC 分片解密
- 分片顺序下载、TS 合并
- DASH 场景下音视频分离下载，再用 moviepy 合成

## 技术点

| 环节 | 用到的技术 |
|---|---|
| 请求与鉴权 | `requests`、自定义 headers、时效性 token 参数 |
| 播放列表解析 | 正则提取 `URI`、`IV`、分片列表 |
| 解密 | `pycryptodome`，AES-128-CBC，十六进制 IV 转二进制 |
| 媒体处理 | moviepy（TS 合并 / 音视频合成） |

## 目录

```
src/luffy_AES.py                        HLS：解析 + 解密 + 下载合并
src/音视频爬取合成-bilibili适用.py      DASH：音视频分离下载 + 合成
```

## 运行

```bash
pip install requests pycryptodome moviepy
python src/luffy_AES.py
```

## 说明

仅用于学习流媒体协议（m3u8、分片加密、DASH 音视频分离）的实现原理，请勿用于侵犯版权的内容。
