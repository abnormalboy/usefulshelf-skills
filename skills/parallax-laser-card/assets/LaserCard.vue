<script setup lang="ts">
import { computed, onBeforeUnmount, onMounted, ref, watch } from 'vue'

const props = withDefaults(defineProps<{
  depth?: number
  glow?: number
  autoRotate?: boolean
  lang?: 'zh' | 'en'
  brand?: string
  titlePrefix?: string
  titleStrong?: string
  caption?: string
}>(), {
  depth: 48,
  glow: 70,
  autoRotate: false,
  lang: 'zh',
  brand: 'USEFUL SHELF / INTERACTION LAB',
  caption: 'PARALLAX\nCONTOUR STUDY',
})

const resolvedTitlePrefix = computed(() =>
  props.titlePrefix ?? (props.lang === 'en' ? 'Light, in' : '光，有了'),
)
const resolvedTitleStrong = computed(() =>
  props.titleStrong ?? (props.lang === 'en' ? 'depth.' : '纵深。'),
)
const captionLines = computed(() => props.caption.split('\n'))

const surface = ref<HTMLElement | null>(null)
const reducedMotion = ref(false)
const style = computed(() => ({
  '--depth': `${Math.max(0, Math.min(100, props.depth))}px`,
  '--glow': Math.max(0, Math.min(100, props.glow)) / 100,
}))
let frame = 0
let targetX = 0
let targetY = 0
let currentX = 0
let currentY = 0
let hovering = false
let visible = true
let observer: IntersectionObserver | undefined
let motionQuery: MediaQueryList | undefined

function paint(x: number, y: number) {
  const element = surface.value
  if (!element) return
  element.style.setProperty('--rx', `${-y * 12}deg`)
  element.style.setProperty('--ry', `${x * 16}deg`)
  element.style.setProperty('--mx', `${50 + x * 35}%`)
  element.style.setProperty('--my', `${50 + y * 35}%`)
  element.style.setProperty('--hue', `${x * 55}deg`)
  element.style.setProperty('--glint', `${125 + x * 28}deg`)
}

function tick(time: number) {
  frame = 0
  if (!visible || document.hidden || reducedMotion.value) return
  const autoplay = props.autoRotate && !hovering
  if (autoplay) {
    targetX = Math.sin(time / 1700) * 0.65
    targetY = Math.cos(time / 2200) * 0.5
  }
  currentX += (targetX - currentX) * 0.12
  currentY += (targetY - currentY) * 0.12
  paint(currentX, currentY)
  if (autoplay || Math.abs(targetX - currentX) + Math.abs(targetY - currentY) > 0.001) {
    frame = requestAnimationFrame(tick)
  }
}

function start() {
  if (!frame && visible && !document.hidden && !reducedMotion.value) frame = requestAnimationFrame(tick)
}

function move(event: PointerEvent) {
  if (reducedMotion.value) return
  const bounds = (event.currentTarget as HTMLElement).getBoundingClientRect()
  hovering = true
  targetX = Math.max(-1, Math.min(1, (event.clientX - bounds.left) / bounds.width * 2 - 1))
  targetY = Math.max(-1, Math.min(1, (event.clientY - bounds.top) / bounds.height * 2 - 1))
  start()
}

function reset() {
  hovering = false
  targetX = 0
  targetY = 0
  start()
}

function updateMotion() {
  reducedMotion.value = Boolean(motionQuery?.matches)
  cancelAnimationFrame(frame)
  frame = 0
  currentX = currentY = targetX = targetY = 0
  paint(0, 0)
  start()
}

function visibilityChanged() {
  if (document.hidden) { cancelAnimationFrame(frame); frame = 0 }
  else start()
}

watch(() => props.autoRotate, reset)
onMounted(() => {
  motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)')
  motionQuery.addEventListener('change', updateMotion)
  updateMotion()
  observer = new IntersectionObserver(([entry]) => {
    visible = Boolean(entry?.isIntersecting)
    if (visible) start()
    else { cancelAnimationFrame(frame); frame = 0 }
  })
  if (surface.value) observer.observe(surface.value)
  document.addEventListener('visibilitychange', visibilityChanged)
})
onBeforeUnmount(() => {
  cancelAnimationFrame(frame)
  observer?.disconnect()
  motionQuery?.removeEventListener('change', updateMotion)
  document.removeEventListener('visibilitychange', visibilityChanged)
})
</script>

<template>
  <div class="laser-stage" :style="style" role="img" :aria-label="lang === 'en' ? 'Laser card: layered colorful contours change with the viewing angle' : '镭射卡片效果：多层彩色轮廓随视角展开'" @pointermove="move" @pointerleave="reset" @pointerup="reset" @pointercancel="reset">
    <div ref="surface" class="laser-card" :class="{ 'motion-reduced': reducedMotion }">
      <div class="laser-base" />
      <div class="laser-foil" />
      <svg class="laser-engrave" viewBox="0 0 330 418" fill="none" aria-hidden="true">
        <path d="M14 25v-10h10M316 25v-10h-10M14 393v10h10M316 393v10h-10" stroke="#9ec5ff" stroke-opacity="0.38" stroke-width="1" />
        <path d="M13 146h6M13 164h4M13 182h6M13 200h4M13 218h6M311 146h6M313 164h4M311 182h6M313 200h4M311 218h6" stroke="#b8d4ff" stroke-opacity="0.28" stroke-width="1" />
        <circle cx="165" cy="196" r="108" stroke="#9ad8ff" stroke-opacity="0.1" stroke-dasharray="2 7" />
        <line x1="24" y1="53" x2="306" y2="53" stroke="#ffffff" stroke-opacity="0.09" />
        <line x1="24" y1="352" x2="306" y2="352" stroke="#ffffff" stroke-opacity="0.09" />
      </svg>
      <div class="laser-contours" aria-hidden="true">
        <i v-for="index in 12" :key="index" class="laser-contour" :style="{ '--i': index - 1 }" />
      </div>
      <div class="laser-type" aria-hidden="true">
        <div class="laser-header">
          <span class="laser-brand">{{ brand }}</span>
          <span class="laser-edition">NO. 01</span>
        </div>
        <div class="laser-name"><span>{{ resolvedTitlePrefix }}</span><strong>{{ resolvedTitleStrong }}</strong></div>
        <div class="laser-caption">
          <span>
            <template v-for="(line, index) in captionLines" :key="index">
              <br v-if="index > 0">{{ line }}
            </template>
          </span>
          <span class="laser-arrow">↗</span>
        </div>
      </div>
      <div class="laser-edge" />
    </div>
  </div>
</template>

<style scoped>
.laser-stage {
  display: grid;
  place-items: center;
  width: 100%;
  min-height: 470px;
  padding: 40px 30px;
  perspective: 1120px;
  touch-action: pan-y;
}
.laser-card {
  --rx: 0deg;
  --ry: 0deg;
  --mx: 50%;
  --my: 50%;
  --hue: 0deg;
  --glint: 125deg;
  position: relative;
  width: min(100%, 332px);
  aspect-ratio: 0.79;
  transform-style: preserve-3d;
  transform: rotateX(var(--rx)) rotateY(var(--ry));
}
.laser-base,
.laser-foil,
.laser-engrave,
.laser-edge {
  position: absolute;
  inset: 0;
  border-radius: 24px;
}
.laser-base {
  background:
    radial-gradient(ellipse 84% 62% at 24% 12%, #1d2c4d 0%, #0d1426 52%, #060a14 100%);
  border: 1px solid rgba(164, 198, 255, 0.34);
  box-shadow:
    0 34px 66px -18px rgba(3, 8, 22, 0.85),
    0 12px 24px -10px rgba(4, 12, 30, 0.65),
    0 0 0 1px rgba(8, 13, 25, 0.9);
}
.laser-foil {
  background:
    radial-gradient(ellipse 72% 60% at var(--mx) var(--my), rgba(152, 245, 238, 0.26), rgba(114, 168, 255, 0.08) 42%, transparent 68%),
    linear-gradient(var(--glint), transparent 28%, rgba(255, 255, 255, 0.14) 47%, rgba(166, 238, 255, 0.12) 52%, transparent 68%),
    repeating-linear-gradient(118deg, rgba(168, 230, 255, 0.05) 0 1px, transparent 1px 5px);
  transform: translateZ(1px);
  pointer-events: none;
}
.laser-engrave {
  width: 100%;
  height: 100%;
  transform: translateZ(3px);
  pointer-events: none;
}
.laser-contours {
  position: absolute;
  inset: 52px 26px 76px;
  transform-style: preserve-3d;
}
.laser-contour {
  position: absolute;
  inset: calc(var(--i) * 5.8px) calc(var(--i) * 4px);
  border-radius: 43% 57% 60% 40% / 44% 34% 66% 56%;
  transform: translateZ(calc(var(--depth) * var(--i) / 11)) rotate(calc(var(--i) * -7deg));
}
.laser-contour::before,
.laser-contour::after {
  content: '';
  position: absolute;
  inset: 0;
  border-radius: inherit;
  padding: 1.6px;
  background: conic-gradient(
    from calc(var(--hue) + var(--i) * 14deg),
    #8efdf0,
    #6ab5ff,
    #c6a3ff,
    #ff8ec7,
    #ffe59c,
    #8efdf0
  );
  mask: linear-gradient(#fff 0 0) content-box exclude, linear-gradient(#fff 0 0);
  -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
  -webkit-mask-composite: xor;
  mask-composite: exclude;
  opacity: var(--glow);
}
.laser-contour::after {
  inset: -2px;
  padding: 4.5px;
  filter: blur(5.5px);
}
.laser-type {
  position: absolute;
  inset: 26px 26px 24px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  color: #f6f9ff;
  transform: translateZ(calc(var(--depth) + 10px));
  pointer-events: none;
}
.laser-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
}
.laser-brand {
  font: 600 9px/1.4 ui-monospace, SFMono-Regular, Menlo, monospace;
  letter-spacing: 0.14em;
  color: #cddbf0;
}
.laser-edition {
  padding: 2px 7px;
  border-radius: 999px;
  border: 1px solid rgba(186, 214, 255, 0.34);
  background: rgba(11, 18, 34, 0.65);
  font: 600 8.5px/1.3 ui-monospace, SFMono-Regular, Menlo, monospace;
  letter-spacing: 0.12em;
  color: #e4f1ff;
}
.laser-name {
  display: grid;
  gap: 2px;
  margin-top: 46px;
  text-shadow:
    0 2px 14px rgba(5, 10, 24, 0.98),
    0 0 26px rgba(5, 10, 24, 0.9),
    0 8px 30px rgba(5, 10, 24, 0.88);
}
.laser-name span {
  font-size: 22px;
  font-weight: 500;
  letter-spacing: 0.14em;
  color: #e2ecfb;
}
.laser-name strong {
  font-size: 62px;
  line-height: 1.2;
  letter-spacing: -0.04em;
  font-weight: 680;
  color: #ffffff;
}
.laser-caption {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  font: 500 9px/1.65 ui-monospace, SFMono-Regular, Menlo, monospace;
  letter-spacing: 0.14em;
  color: #cddbf0;
}
.laser-arrow {
  display: inline-grid;
  place-items: center;
  width: 34px;
  height: 34px;
  border-radius: 50%;
  border: 1px solid rgba(205, 229, 255, 0.38);
  background: rgba(13, 22, 42, 0.56);
  font: 500 18px/1 sans-serif;
  color: #f4f9ff;
}
.laser-edge {
  border: 1px solid rgba(208, 232, 255, 0.42);
  box-shadow:
    inset 0 1px 1.5px rgba(255, 255, 255, 0.48),
    inset 0 -1.5px 3px rgba(108, 184, 255, 0.24);
  transform: translateZ(2px);
  pointer-events: none;
}
.motion-reduced {
  transform: none;
}
.motion-reduced .laser-contour {
  transform: rotate(calc(var(--i) * -7deg));
}
@media (max-width: 600px) {
  .laser-stage {
    min-height: 396px;
    padding: 30px 22px;
  }
  .laser-card {
    width: min(100%, 280px);
  }
  .laser-name strong {
    font-size: 52px;
  }
}
@media (prefers-reduced-motion: reduce) {
  .laser-card {
    transform: none;
  }
}
</style>
