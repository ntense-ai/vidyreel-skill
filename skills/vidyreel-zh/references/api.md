# VidyReel 项目 API v1

仅对已连接的账号使用。服务地址为 `https://vidyreel.com/api/v1`。仅向该 HTTPS 来源和 API 路径发送 `Authorization: Bearer <项目密钥>`。拒绝重定向，不把密钥写入网址或日志。除原始文件传输外，使用 UTF-8 JSON。

## 认证与重试

在[项目密钥页面](https://vidyreel.com/account/api)创建、命名、授权和撤销密钥。新密钥仅显示一次，保存到私有凭据存储。密钥无法管理其他密钥。`GET /me` 返回账号标识 `accountId`、权限 `scopes` 和当前限制 `limits`。更换密钥后仍须核对账号。

沿用响应中的 ID。列表使用 `limit`（默认 20，上限 100）和 `cursor`，跟随 `nextCursor` 直到为空。每个新 POST 操作使用新的 UUID 作为 `Idempotency-Key`。写入超时先查询状态。只有原请求内容完全一致时才可沿用原键核对结果，不能另起请求重复制作。相同键配不同内容会返回 409。

## 素材

| 请求 | 权限 | 结果 |
|---|---|---|
| GET /assets | assets:read | 200，素材列表和下一页游标 |
| GET /assets/{id} | assets:read | 200，名称、字节数、SHA-256、状态和引用情况 |
| POST /assets | assets:write | 201，新建待上传记录，或 200，复用相同的就绪素材 |
| PUT /assets/{id}/content | assets:write | 200，校验成功 |
| GET /assets/{id}/content | assets:read | 原始文件，支持 Range，核对长度和 SHA-256 |
| DELETE /assets/{id} | assets:write | 204，已删除，仍被引用时返回 409 |

上传前声明 `name`、`bytes` 和小写十六进制 `sha256`，然后以 `application/octet-stream` 发送对应字节。中断后先查状态，只复用校验一致的文件，不凭同名覆盖。支持 PNG、JPG、JPEG、WebP、MP3、WAV、M4A、AAC、OGG、OGA、WebM、TXT 和 Markdown。默认每个文件最多 25 MiB，每片最多 20 个、共 100 MiB，每个账号最多 1 GiB，以服务返回值为准。所选文件名不得重复，任何大小写的 `intent.md` 均为保留名称。

## 短片与网页草稿

| 请求 | 权限 | 结果 |
|---|---|---|
| GET /projects | projects:read | 200，分页列出项目，可按状态筛选 |
| GET /projects/{id} | projects:read | 200，项目详情和对应版本的 ETag |
| POST /projects | films:create | 202，受理后立即排队，返回 ID、版本和状态 |
| DELETE /projects/{id} | drafts:delete | 204，仅限自己的未提交草稿，保留素材。If-Match 须带引号并使用最新版本号 |
| GET /projects/{id}/status | projects:read | 200，返回状态和等待间隔 retryAfterSeconds |
| GET /projects/{id}/download | films:download | 200，完整视频，或 206，部分视频。尚未发布时返回 409 |

网页草稿只能在网页创建、编辑和提交。API 可读取、同步或经明确授权删除未提交草稿。旧项目的原始创意可能为空。

### 新建短片

用户确认创意、素材和适用费用后才能提交。把 `intent.md` 按 UTF-8 读为一个字符串，去掉开头的 BOM，保留换行。用 JSON 序列化，不把创意当作附件。正文须包含非空白字符，不能包含 NUL，最多 12,000 个 Unicode 码点（含空白和换行）。片名和素材可选。素材须属于当前账号且已就绪。用途见[素材指南](workspace.md)，未指定时用 `auto`。

```json
{
  "title": "花园派对邀请函",
  "intent": "从 garden.jpg 里的红木门开始。\n逐字朗读 script.md 中的邀请语。",
  "assets": [{"id":"asset_garden","use":"place"},{"id":"asset_script","use":"script"}]
}
```

受理只表示进入队列。被拒绝时保留本地内容，说明原因并停止。不要自动重新提交。状态为 `queued`、`preparing`、`creating`、`reviewing` 时按建议间隔查询。遇到 `draft`、`ready`、`failed`、`cancelled` 停止。只有 `ready` 可下载。断点续传时用 `Range` 和带相同 ETag 的 `If-Range`，若返回 200 则从头开始。检查类型、长度和可用摘要，忽略建议文件名中的目录。

## 同步与错误

[同步](sync.md)使用 `GET /sync` 和 `GET /sync?cursor={opaque}`，需要 `projects:read` 和 `assets:read`。按 `nextCursor` 翻页，最后一页的 `checkpoint` 用作下次游标。游标绑定账号和权限，410 表示过期。按 ID 获取项目详情和素材摘要。处理 `action: removed`、关联变化和可用状态变化，保留本地副本。

| HTTP | 处理 |
|---|---|
| 400、413、422 | 按提示修正参数、大小或文件，保留原稿 |
| 401、403 | 停止自动重试，私下核实密钥和权限 |
| 404 | 核对项目，可能不存在或无权访问 |
| 409、412 | 说明冲突，保留本地修改并刷新，不强制覆盖或重复创建 |
| 429、503 | 遵守 Retry-After，限制读取重试次数，写入保留原请求键 |
