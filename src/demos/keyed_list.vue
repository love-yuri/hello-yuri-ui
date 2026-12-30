<script setup lang="ts">
import { ref } from 'yuri-ui'
const toys = ref([
  { id: 10, name: '毛线球' },
  { id: 24, name: '逗猫棒' }
])
const choice = ref('尚未选择')
function pick(name: string): void { choice.value = name }
</script>
<template>
  <VBox class="items-center">
    <span>玩具 · {{ choice }}</span>
    <Button v-for="toy in toys" :key="toy.id"
            @click="pick(toy.name)">{{ toy.name }}</Button>
  </VBox>
</template>