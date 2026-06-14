# Draw.io SVG 交互功能使用指南

## 功能说明

该功能允许你在 Draw.io 绘制的 SVG 图上实现：

- **鼠标悬停**：显示元素的标题和描述信息，并高亮显示元素
- **点击跳转**：点击元素跳转到关联的 Markdown 页面

## 使用步骤

### 1. 准备 SVG 文件

在 draw.io 中绘制图形后，导出为 SVG 格式。确保：

- 每个需要交互的元素都有唯一的 ID（draw.io 会自动生成 `data-cell-id` 属性）
- 将 SVG 文件放到 `docs/public/` 目录下

### 2. 创建链接配置文件

**方式一：自动匹配（推荐）**

创建与 SVG 文件同名的 JSON 配置文件（将 `.svg` 替换为 `.json`）：

```
docs/public/
├── architecture.svg      # SVG 文件
└── architecture.json     # 对应的配置文件（自动生成）
```

在 Markdown 中使用：

```markdown
<DrawioInteractive svg-path="/architecture.svg" />
```

**方式二：手动指定**

如果需要自定义配置文件名称，可以手动指定 `links-path` 参数：

```markdown
<DrawioInteractive svg-path="/my-diagram.svg" links-path="/custom-config.json" />
```

**配置文件格式：**

```json
{
  "元素ID": {
    "title": "显示标题",
    "description": "悬停时显示的详细描述",
    "link": "/目标页面路径"
  }
}
```

**重要：路径格式说明**

- ✅ 正确：`"/nav/"` 或 `"/test"` （不要包含 .md 扩展名）
- ❌ 错误：`"/nav/index.md"` 或 `"/test.md"`

**示例：**

```json
{
  "Gg2b-UC-ow7QmlThyTZI-1": {
    "title": "用户模块",
    "description": "包含用户注册、登录、个人信息管理等功能",
    "link": "/modules/user"
  },
  "Gg2b-UC-ow7QmlThyTZI-2": {
    "title": "订单模块",
    "description": "处理订单创建、支付、查询等业务逻辑",
    "link": "/modules/order"
  }
}
```

### 3. 在 Markdown 中使用组件

**单个 SVG：**

```markdown
<DrawioInteractive svg-path="/drawio.svg" />
```

**多个 SVG：**

```markdown
## 系统架构图

<DrawioInteractive svg-path="/architecture.svg" />

## 业务流程图

<DrawioInteractive svg-path="/flowchart.svg" />

## 网络拓扑图

<DrawioInteractive svg-path="/network.svg" />
```

**自定义配置文件路径：**

```markdown
<DrawioInteractive svg-path="/diagram.svg" links-path="/custom-links.json" />
```

## 配置参数

| 参数       | 类型   | 必填 | 默认值                 | 说明             |
| ---------- | ------ | ---- | ---------------------- | ---------------- |
| svg-path   | String | 是   | -                      | SVG 文件路径     |
| links-path | String | 否   | 自动根据 svg-path 生成 | 链接配置文件路径 |

## 多 SVG 管理示例

### 项目结构

```
docs/
├── public/
│   ├── architecture.svg        # 系统架构图
│   ├── architecture.json       # 架构图配置
│   ├── flowchart.svg           # 业务流程图
│   ├── flowchart.json          # 流程图配置
│   ├── network.svg             # 网络拓扑图
│   ├── network.json            # 网络图配置
│   └── logo.png
└── guide.md                    # 使用这些图的页面
```

### 配置文件示例

**architecture.json:**

```json
{
  "arch-element-1": {
    "title": "前端层",
    "description": "Vue.js + VitePress 构建的用户界面",
    "link": "/guide/frontend"
  },
  "arch-element-2": {
    "title": "后端层",
    "description": "Node.js API 服务",
    "link": "/guide/backend"
  }
}
```

**flowchart.json:**

```json
{
  "flow-step-1": {
    "title": "用户登录",
    "description": "用户输入账号密码进行登录",
    "link": "/guide/login"
  },
  "flow-step-2": {
    "title": "数据验证",
    "description": "验证用户输入的合法性",
    "link": "/guide/validation"
  }
}
```

### 在页面中使用

```markdown
# 系统文档

## 架构设计

<DrawioInteractive svg-path="/architecture.svg" />

## 业务流程

<DrawioInteractive svg-path="/flowchart.svg" />

## 网络部署

<DrawioInteractive svg-path="/network.svg" />
```

## 如何获取元素 ID

1. 用文本编辑器打开 SVG 文件
2. 查找 `data-cell-id` 属性
3. 复制对应的 ID 值

或者：

1. 在浏览器中打开 SVG 文件
2. 右键点击元素，选择"检查"
3. 查看父级元素的 `data-cell-id` 属性

## 常见错误

### 错误 1：路径包含 .md 扩展名

❌ 错误配置：

```json
{
  "elementId": {
    "link": "/test.md"
  }
}
```

✅ 正确配置：

```json
{
  "elementId": {
    "link": "/test"
  }
}
```

### 错误 2：路径不以 / 开头

❌ 错误配置：

```json
{
  "elementId": {
    "link": "test"
  }
}
```

✅ 正确配置：

```json
{
  "elementId": {
    "link": "/test"
  }
}
```

### 错误 3：路径重复或格式错误

如果出现类似 `C:\C:\Users\...` 或 `/path/index.md.md` 的错误，说明路径格式不正确。请确保：

- 路径以 `/` 开头
- 不包含 `.md` 扩展名
- 不使用相对路径（如 `../test`）

### 错误 4：JSON 文件不存在

如果看到 `Links config file not found` 警告，请检查：

- JSON 文件是否存在于 `public` 目录
- 文件名是否与 SVG 文件名匹配（或使用 `links-path` 指定正确路径）

## 样式定制

如需自定义样式，可以覆盖以下 CSS 类：

```scss
// 高亮效果
.drawio-highlight {
  filter: drop-shadow(0 0 8px rgba(64, 158, 255, 0.6));
  stroke: #409eff !important;
  stroke-width: 2px !important;
}

// 提示框样式
.drawio-tooltip {
  background: white;
  border: 1px solid #e4e7ed;
  border-radius: 4px;
  padding: 12px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}
```

## 注意事项

1. SVG 文件和 JSON 配置文件必须放在 `public` 目录下
2. **链接路径不要包含 `.md` 扩展名**，VitePress 会自动处理
3. 链接路径应该以 `/` 开头（相对于站点根目录）
4. 确保目标 Markdown 页面存在
5. 组件只在客户端渲染时生效（SSR 不生效）
6. 推荐使用同名 JSON 文件的方式管理多个 SVG，便于维护

基本上是的，但为了确保它在其他 VitePress 项目中完美运行，你需要复制**三个部分**，而不仅仅是组件文件。

以下是完整的迁移清单：

### 1. 复制核心组件文件

将 [DrawioInteractive.vue](file://c:\Users\20173\Documents\myFiles\code\vitepress-nav-template-main\docs.vitepress\theme\components\DrawioInteractive.vue) 复制到新项目的 `.vitepress/theme/components/` 目录下。

### 2. 注册全局组件 (关键步骤)

在新项目的 `.vitepress/theme/index.ts` (或 `index.js`)中注册该组件，否则 Markdown 无法识别 `<DrawioInteractive>` 标签。

```typescript
// .vitepress/theme/index.ts
import DefaultTheme from 'vitepress/theme'
import DrawioInteractive from './components/DrawioInteractive.vue' // 引入组件

export default {
  extends: DefaultTheme,
  enhanceApp({ app }) {
    // 注册为全局组件
    app.component('DrawioInteractive', DrawioInteractive)
  },
}
```

### 3. 准备 SVG 和 JSON 文件

- 将你的 `.svg`文件放入新项目的 `docs/public/` 目录。
- 创建对应的 `.json` 配置文件（同名），也放在 `docs/public/` 目录。

---

### 🚀 快速迁移脚本 (可选)

如果你经常需要迁移，可以创建一个简单的文件夹结构模板：

```text
新项目根目录/
└── docs/
    ├── .vitepress/
    │   └── theme/
    │       ├── components/
    │       │   └── DrawioInteractive.vue  <-- 复制这里
    │       └── index.ts                   <-- 修改这里注册组件
    └── public/
        ├── my-diagram.svg                 <-- 放入 SVG
        └── my-diagram.json                <-- 放入配置
```

### ⚠️ 注意事项

1.  **依赖项**：确保新项目已经安装了 `vitepress`。该组件没有额外的第三方依赖（如 jQuery 等），只使用了 Vue 3 和 VitePress 内置路由，所以兼容性很好。
2.  **路径问题**：确保 `svg-path` 和 `links-path` (如果手动指定) 是以 `/` 开头的绝对路径，指向 `public` 目录下的文件。
3.  **TypeScript**：如果新项目是 TypeScript 项目，确保 `index.ts` 中的导入路径正确。如果是 JavaScript，将 `index.ts` 改为 `index.js` 并调整导入语句。

只要完成这三步，你就可以在任何 VitePress 项目中直接使用 `<DrawioInteractive svg-path="/xxx.svg" />` 了！
