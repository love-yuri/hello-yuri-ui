<script setup lang="ts">
import { ref } from 'yuri-ui'
const awake = ref(true)
function toggle(): void { awake.value = !awake.value }
</script>
<template>
  <VBox class="items-center gap-4">
    <span class="text-slate-500 text-xl"
      :class="{ 'text-emerald-600': awake,
                'text-rose-500': !awake }">
      {{ awake ? '想出去玩' : '想睡觉' }}
    </span>
    <Button @click="toggle">切换心情</Button>
  </VBox>
</template>