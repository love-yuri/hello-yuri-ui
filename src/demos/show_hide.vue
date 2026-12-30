<script setup lang="ts">
import { ref } from 'yuri-ui'
const open = ref(true)
const volume = ref(0.5)
function toggle(): void { open.value = !open.value }
</script>

<template>
  <VBox class="items-center gap-3">
    <Slider v-show="open" v-model="volume" width="172" />
    <Button @click="toggle">
      {{ open ? '收起滑块' : '展开滑块' }}
    </Button>
  </VBox>
</template>