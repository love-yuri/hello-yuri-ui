<script setup lang="ts">
import { ref } from 'yuri-ui'

const on = ref(false)
function flip(): void { on.value = !on.value }
</script>
<template>
  <VBox class="gap-2 items-center">
    <span class="lamp" :class="{ lit: on }">小夜灯</span>
    <Button @click="flip">开关</Button>
  </VBox>
</template>
<style scoped>
.lamp { color: #757594; padding: 6px 12px; }
.lit { color: #98520a; background: #ffdf87; }
</style>