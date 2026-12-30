<script setup lang="ts">
import { ref } from 'yuri-ui'
const step = ref(0)
function next(): void {
  step.value++
  step.value %= 3
}
</script>

<template>
  <Button @click="next">下一步 · {{ step }}</Button>
</template>