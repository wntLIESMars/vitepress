<template>
  <div class="drawio-interactive-container" ref="containerRef">
    <!-- SVG 容器 -->
    <div
      class="drawio-svg-wrapper"
      v-html="svgContent"
      @click="handleSvgClick"
      @mouseover="handleSvgMouseOver"
      @mouseout="handleSvgMouseOut"
    ></div>

    <!-- 悬停提示框 -->
    <Transition name="tooltip">
      <div
        v-if="tooltip.visible"
        class="drawio-tooltip"
        :style="{ left: tooltip.x + 'px', top: tooltip.y + 'px' }"
      >
        <div class="tooltip-title">{{ tooltip.title }}</div>
        <div class="tooltip-description">{{ tooltip.description }}</div>
      </div>
    </Transition>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, computed } from 'vue'
import { useRouter } from 'vitepress'

interface LinkConfig {
  title: string
  description: string
  link: string
}

interface LinksMap {
  [key: string]: LinkConfig
}

const props = defineProps<{
  svgPath: string
  linksPath?: string
}>()

const router = useRouter()
const containerRef = ref<HTMLElement | null>(null)
const svgContent = ref('')
const linksMap = ref<LinksMap>({})
const highlightedElement = ref<SVGElement | null>(null)

const tooltip = ref({
  visible: false,
  title: '',
  description: '',
  x: 0,
  y: 0,
})

// 加载 SVG 文件
const loadSvg = async () => {
  try {
    const response = await fetch(props.svgPath)
    svgContent.value = await response.text()
  } catch (error) {
    console.error('Failed to load SVG:', error)
  }
}

// 加载链接配置
const loadLinks = async () => {
  try {
    let linksFilePath = props.linksPath

    // 如果没有指定 linksPath，则根据 svgPath 自动生成
    if (!linksFilePath && props.svgPath) {
      // 从 svgPath 提取文件名，将 .svg 替换为 .json
      const svgFileName = props.svgPath.split('/').pop() || ''
      const jsonFileName = svgFileName.replace(/\.svg$/i, '.json')
      linksFilePath = props.svgPath.replace(svgFileName, jsonFileName)
    }

    // 如果还是没有路径，使用默认值
    if (!linksFilePath) {
      linksFilePath = '/drawio-links.json'
    }

    const response = await fetch(linksFilePath)
    if (!response.ok) {
      console.warn(`Links config file not found: ${linksFilePath}`)
      linksMap.value = {}
      return
    }
    linksMap.value = await response.json()
  } catch (error) {
    console.error('Failed to load links config:', error)
    linksMap.value = {}
  }
}

// 获取元素 ID
const getElementId = (element: Element): string | null => {
  let current: Element | null = element
  while (current && current !== containerRef.value) {
    const cellId = current.getAttribute('data-cell-id')
    if (cellId) {
      return cellId
    }
    current = current.parentElement
  }
  return null
}

// 处理点击事件
const handleSvgClick = (event: MouseEvent) => {
  const target = event.target as Element
  const elementId = getElementId(target)

  if (elementId && linksMap.value[elementId]) {
    const linkConfig = linksMap.value[elementId]
    // 确保路径以 / 开头，并且不包含 .md 扩展名
    let path = linkConfig.link
    // 1. 如果是外部链接 (http/https)，直接新窗口打开
    if (path.startsWith('http://') || path.startsWith('https://')) {
      window.open(path, '_blank')
      return
    }

    // 2. 内部路径处理
    if (!path.startsWith('/')) {
      path = '/' + path
    }
    // 移除 .md 扩展名（仅针对 md 文件）
    if (path.endsWith('.md')) {
      path = path.replace(/\.md$/, '')
    }
    // 使用 window.location 进行导航，VitePress 会拦截并处理路由
    window.open(path, '_blank')
  }
}

// 处理鼠标悬停
const handleSvgMouseOver = (event: MouseEvent) => {
  const target = event.target as Element
  const elementId = getElementId(target)

  if (elementId && linksMap.value[elementId]) {
    const linkConfig = linksMap.value[elementId]

    // 高亮元素
    highlightElement(target as SVGElement)

    // 显示提示框
    const rect = containerRef.value?.getBoundingClientRect()
    if (rect) {
      tooltip.value = {
        visible: true,
        title: linkConfig.title,
        description: linkConfig.description,
        x: event.clientX - rect.left + 10,
        y: event.clientY - rect.top - 10,
      }
    }
  }
}

// 处理鼠标移出
const handleSvgMouseOut = (event: MouseEvent) => {
  const target = event.target as Element
  const elementId = getElementId(target)

  if (elementId && linksMap.value[elementId]) {
    // 移除高亮
    removeHighlight()

    // 隐藏提示框
    tooltip.value.visible = false
  }
}

// 高亮元素
const highlightElement = (element: SVGElement) => {
  removeHighlight()

  // 找到包含 data-cell-id 的父元素
  let targetElement: SVGElement | null = element
  while (targetElement && !targetElement.getAttribute('data-cell-id')) {
    targetElement = targetElement.parentElement as SVGElement | null
  }

  if (targetElement) {
    // 添加高亮样式
    const shapes = targetElement.querySelectorAll('rect, ellipse, path, circle')
    shapes.forEach((shape) => {
      shape.classList.add('drawio-highlight')
    })
    highlightedElement.value = targetElement
  }
}

// 移除高亮
const removeHighlight = () => {
  if (highlightedElement.value) {
    const shapes = highlightedElement.value.querySelectorAll('.drawio-highlight')
    shapes.forEach((shape) => {
      shape.classList.remove('drawio-highlight')
    })
    highlightedElement.value = null
  }
}

onMounted(() => {
  loadSvg()
  loadLinks()
})
</script>

<style scoped>
.drawio-interactive-container {
  position: relative;
  display: inline-block;
  cursor: pointer;
}

.drawio-svg-wrapper {
  display: inline-block;
}

.drawio-svg-wrapper :deep([data-cell-id]) {
  cursor: pointer;
  transition: all 0.3s ease;
}

.drawio-svg-wrapper :deep(.drawio-highlight) {
  filter: drop-shadow(0 0 8px rgba(158, 75, 213, 0.6));
  stroke: #a11e84 !important;
  stroke-width: 2px !important;
  opacity: 0.9;
}

.drawio-tooltip {
  position: absolute;
  background: rgba(52, 50, 50, 0.143);
  border: 1px solid #e4e7ed;
  border-radius: 4px;
  padding: 12px;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  z-index: 1000;
  max-width: 300px;
  pointer-events: none;
}

.tooltip-title {
  font-weight: bold;
  color: #303133;
  margin-bottom: 4px;
  font-size: 14px;
}

.tooltip-description {
  color: #606266;
  font-size: 12px;
  line-height: 1.5;
}

.tooltip-enter-active,
.tooltip-leave-active {
  transition: opacity 0.3s ease, transform 0.3s ease;
}

.tooltip-enter-from,
.tooltip-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}
</style>
