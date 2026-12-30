<script setup lang="ts">
import { ref } from 'yuri-ui'
const cat = ref({ name: '橘子', age: 2 })
</script>

<template>
  <VBox class="items-center gap-2">
    <h3>{{ cat.name }}的生日</h3>
    <span>明年就 {{ cat.age + 1 }} 岁了</span>
  </VBox>
</template>