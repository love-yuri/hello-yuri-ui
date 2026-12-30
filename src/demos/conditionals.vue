<script setup lang="ts">
import { ref } from 'yuri-ui'
const hungry = ref(true)
function toggle(): void { hungry.value = !hungry.value }
</script>

<template>
  <VBox class="items-center gap-3">
    <h3 v-if="hungry">肚子咕咕叫</h3>
    <h3 v-else>吃饱啦</h3>
    <Button @click="toggle">切换状态</Button>
  </VBox>
</template>