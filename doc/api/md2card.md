openapi: 3.1.0
info:
  title: MD2Card API
  version: "1.0.0"
  description: |
    Convert Markdown to card images. Private-deploy focused endpoint.
    Auth via `x-api-key` header.
servers:
  - url: https://{domain}
    variables:
      domain:
        default: localhost:3000
        description: Your MD2Card deployment domain (e.g., api.example.com)
paths:
  /api/generate:
    post:
      summary: Generate card images from Markdown
      description: Convert Markdown text into one or multiple card images.
      security:
        - ApiKeyAuth: []
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/GenerateRequest"
            examples:
              basic:
                value:
                  markdown: "# Hello World\nmd2card api 文档"
                  theme: "apple-notes"
                  width: 440
                  height: 586
      responses:
        "200":
          description: Images generated successfully
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/GenerateResponse"
              examples:
                ok:
                  value:
                    images:
                      - url: "https://example-cos/screenshots/123456_abc.png"
                        fileName: "screenshots/123456_abc.png"
        "400":
          description: Bad request / validation error
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
        "401":
          description: Missing or invalid API key
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
        "408":
          description: Processing timeout (server-side ~60s limit)
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
        "500":
          description: Internal server error during rendering/upload
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"
components:
  securitySchemes:
    ApiKeyAuth:
      type: apiKey
      in: header
      name: x-api-key
  schemas:
    GenerateRequest:
      type: object
      additionalProperties: false
      properties:
        markdown:
          type: string
          description: Markdown 内容；为空时将使用默认示例。
          default: "# 默认 markdown"
        theme:
          type: string
          description: 主题样式 ID（见下方主题枚举表）。
          default: "apple-notes"
        themeMode:
          type: string
          description: 主题模式（如 light-mode / dark-mode / pink-mode 等，仅部分主题支持）。
        width:
          type: integer
          description: 卡片宽度（像素）。
          default: 440
        height:
          type: integer
          description: 卡片高度（像素）。
          default: 586
        splitMode:
          type: string
          description: 分割模式；autoSplit 自动分页、noSplit 不分页、hrSplit 按 `---` 水平分割线分页。
          enum: [autoSplit, noSplit, hrSplit]
          default: "noSplit"
        mdxMode:
          type: boolean
          description: 是否启用 MDX 模式。
          default: false
        overHiddenMode:
          type: boolean
          description: 是否启用溢出隐藏模式（单卡片裁切）。
          default: false
      required: []
    GenerateResponse:
      type: object
      required: [images]
      properties:
        images:
          type: array
          description: 生成图片列表；启用分页时返回多张。
          items:
            type: object
            required: [url, fileName]
            properties:
              url:
                type: string
                format: uri
                description: 图片直链 URL（默认上传至腾讯云 COS 后返回）。
              fileName:
                type: string
                description: 对应存储文件名或相对路径。
    ErrorResponse:
      type: object
      properties:
        error:
          type: string
          description: 错误标题
        message:
          type: string
          description: 详细信息


import os, requests

BASE = "https://md2card.cn"
API_KEY = os.environ["MD2CARD_API_KEY"]

payload = {
  "markdown": "# 笔记\n\n这是 **MD2Card** 示例。",
  "theme": "minimal",
  "width": 1080,
  "height": 1440,
  "splitMode": "autoSplit"
}

resp = requests.post(
    f"{BASE}/api/generate",
    headers={"x-api-key": API_KEY, "Content-Type": "application/json"},
    json=payload,
    timeout=65,  # 服务端约60s超时，这里稍留余量
)
resp.raise_for_status()
print(resp.json())

{
  "cost": 1,
  "images": [
    {
      "url": "https://md2card-com.oss-cn-shenzhen.aliyuncs.com/screenshot/1758027248181_p0wi0s.png",
      "size": 102.67,
      "fileName": "screenshot/1758027248181_p0wi0s.png"
    }
  ],
  "success": true,
  "previewUrl": "https://md2card.cn/zh/editor?id=31a644ec-e036-4a34-ad99-63030379c018"
}
