<script setup>
import { reactive, ref, onMounted, onBeforeUnmount } from 'vue'
import { useWebsocketControls } from '../composables/useWebsocketControls'

const { startMovement, stopMovement } = useWebsocketControls()
const directions = { w: 'forward', a: 'left', s: 'backward', d: 'right' }
const held = reactive(new Map())
const failed = ref(false)
const attempt = ref(0)
const metrics = [
  ['Speed', 'm/s', 'M3 18a10 10 0 1 1 18 0M12 15l5-6'],
  ['Azimuth', '°', 'M12 2 21 22 12 17 3 22Z'],
  ['GPS', '', 'M12 22S4 14 4 10a8 8 0 1 1 16 0q0 4-8 12ZM15 10a3 3 0 1 1-6 0 3 3 0 1 1 6 0'],
  ['Battery', '%', 'M2 6h17v12H2ZM22 10v4M6 10v4M10 10v4'],
]

function press(key, source) {
  if (held.has(key)) return
  held.set(key, source)
  startMovement(directions[key], 1, 'chassis')
}

function release(key, source) {
  if (held.get(key) !== source) return
  held.delete(key)
  stopMovement(directions[key], 'chassis')
}

function releaseAll() {
  held.forEach((source, key) => release(key, source))
}

function keyDown(event) {
  const key = event.key.toLowerCase()
  if (!Object.hasOwn(directions, key) || event.repeat || event.ctrlKey ||
      event.metaKey || event.altKey || event.target.isContentEditable ||
      event.target.closest?.('input, textarea, select')) return
  event.preventDefault()
  press(key, 'keyboard')
}

function keyUp(event) {
  release(event.key.toLowerCase(), 'keyboard')
}

onMounted(() => {
  window.addEventListener('keydown', keyDown)
  window.addEventListener('keyup', keyUp)
  window.addEventListener('blur', releaseAll)
})

onBeforeUnmount(() => {
  releaseAll()
  window.removeEventListener('keydown', keyDown)
  window.removeEventListener('keyup', keyUp)
  window.removeEventListener('blur', releaseAll)
})
</script>

<template>
  <section class="console">
    <div class="monitor">
      <img v-if="!failed" :src="attempt ? `/video?retry=${attempt}` : '/video'"
           alt="NanoBot camera" @error="failed = true" />
      <div v-else role="status">
        Camera unavailable
        <button @click="attempt++; failed = false">Retry</button>
      </div>
    </div>
    <footer>
      <div class="metrics">
        <div v-for="[label, unit, path] in metrics" :key="label">
          <span>
            <svg viewBox="0 0 24 24" aria-hidden="true"><path :d="path" /></svg>
            {{ label }}
          </span>
          <strong>––</strong> {{ unit }}
        </div>
      </div>
      <div class="pad" role="group" aria-label="Hold to drive">
        <button v-for="(direction, key) in directions" :key="key"
                :aria-label="`${key.toUpperCase()} · ${direction}`"
                :aria-pressed="held.has(key)"
                @pointerdown.left.prevent="press(key, $event.pointerId)"
                @pointerup="release(key, $event.pointerId)"
                @pointerleave="release(key, $event.pointerId)"
                @pointercancel="release(key, $event.pointerId)"
                @contextmenu.prevent>{{ key.toUpperCase() }}</button>
      </div>
    </footer>
  </section>
</template>
