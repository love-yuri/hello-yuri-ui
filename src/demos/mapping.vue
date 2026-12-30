<script setup lang="ts">
import { ref } from 'yuri-ui'
const bowls = ref([1, 2, 3])
function fill(): void {
  bowls.value = bowls.value.map(n => n + 1)
}
</script>
<template>
  <VBox class="items-center">
    <span v-for="(n, i) in bowls" :key="i">
      第 {{ i + 1 }} 碗 · {{ n }} 颗
    </span>
    <Button @click="fill">每碗加一颗</Button>
  </VBox>
</template>