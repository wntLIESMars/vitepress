# 功能测试页

## medium-zoom

![medium-zoom](/logo.png)

## vite-plugin-markdown-preview

```vue preview
<template>
  <div class="flex-row-center rounded-lg w-full h-40 bg-blue-500">vue 组件预览测试</div>
</template>
```

## Draw.io SVG 交互演示

### 示例 1：使用默认配置（自动加载 drawio.json）

下面是交互式 Draw.io SVG 示例，鼠标悬停会显示提示信息，点击可跳转到关联页面：

<DrawioInteractive svg-path="/drawio.svg" />

### 示例 2：使用自定义配置文件

如果有多个 SVG，可以指定不同的配置文件：

<DrawioInteractive svg-path="/diagram.svg" links-path="/diagram-links.json" />

**注意：** 如果你不指定 `links-path`，组件会自动根据 SVG 文件名加载对应的 JSON 文件。例如：

- `/drawio.svg` → 自动加载 `/drawio.json`
- `/architecture.svg` → 自动加载 `/architecture.json`
- `/flowchart.svg` → 自动加载 `/flowchart.json`

**配置说明：**

元素与页面的映射关系配置在 JSON 文件中（以 `/drawio-links.json` 为例）：

```json
{
  "Gg2b-UC-ow7QmlThyTZI-1": {
    "title": "元素 A",
    "description": "这是第一个元素的简要说明，点击可以跳转到导航页面",
    "link": "/nav/"
  },
  "Gg2b-UC-ow7QmlThyTZI-2": {
    "title": "元素 B",
    "description": "这是第二个元素的简要说明，点击可以跳转到测试页面",
    "link": "/test"
  }
}
```

**使用方法：**

1. 在 draw.io 中导出 SVG 时，确保每个元素都有唯一的 ID
2. 创建与 SVG 同名的 JSON 配置文件（例如：`my-diagram.svg` → `my-diagram.json`）
3. 在 Markdown 中使用 `<DrawioInteractive>` 组件
4. 组件会自动处理悬停提示和点击跳转

**多 SVG 管理建议：**

```
docs/public/
├── architecture.svg          # 架构图
├── architecture.json         # 架构图的配置
├── flowchart.svg             # 流程图
├── flowchart.json            # 流程图的配置
├── network.svg               # 网络拓扑图
└── network.json              # 网络图的配置
```
