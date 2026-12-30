<script setup lang="ts">
import { ref } from 'yuri-ui'
import Nick from './nick.vue'
const home = ref(true)
function flip(): void { home.value = !home.value }
</script>

<template>
  <VBox class="items-center gap-2">
    <Nick :title="home ? '小橘' : '冒险家'" />
    <Button @click="flip">切换称呼</Button>
  </VBox>
</template>