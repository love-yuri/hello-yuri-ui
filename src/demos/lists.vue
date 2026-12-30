<script setup lang="ts">
import { ref } from 'yuri-ui'
const meals = ref(['三文鱼', '金枪鱼', '三文鱼'])
</script>

<template>
  <VBox>
    <Label v-for="(meal, i) in meals" :key="i">
      第 {{ i + 1 }} 餐  ·  {{ meal }}
    </Label>
  </VBox>
</template>