<script setup lang="ts">
import { ref } from 'yuri-ui'
const hour = ref(8)
function later(): void {
  hour.value = (hour.value + 6) % 24
}
</script>
<template>
  <VBox class="items-center gap-2">
    <h3 v-if="hour < 12">早饭时间</h3>
    <h3 v-else-if="hour < 18">午后小憩</h3>
    <h3 v-else>晚安，橘子</h3>
    <Button @click="later">{{ hour }} 点 · 快进</Button>
  </VBox>
</template>