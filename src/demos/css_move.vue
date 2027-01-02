<script setup lang="ts">
import { ref } from 'yuri-ui'
const away = ref(false)
function move(): void { away.value = !away.value }
</script>
<template>
  <VBox class="items-center gap-2">
    <div class="ball" :class="{ far: away }" />
    <Button @click="move">滚毛线球</Button>
  </VBox>
</template>
<style scoped>
.ball { width: 28px; height: 28px; border-radius: 14px; background: #bc477a;
        transition: transform 260ms ease-out; }
.far { transform: translateX(56px); opacity: 0.75; filter: brightness(1.2); }
</style>
