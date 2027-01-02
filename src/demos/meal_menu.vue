<script setup lang="ts">
import { ref } from 'yuri-ui'
const meal = ref('鳕鱼')
function choose(name: string): void { meal.value = name }
</script>
<template>
  <HBox class="p-3 bg-indigo-100 rounded-xl">
    <Label>晚餐 · {{ meal }}</Label>
    <template #contextmenu>
      <MenuItem @click="choose('虾仁')">改成虾仁</MenuItem>
      <MenuSeparator />
      <MenuItem @click="choose('鳕鱼')">恢复鳕鱼</MenuItem>
    </template>
  </HBox>
</template>
