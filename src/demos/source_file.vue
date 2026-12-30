<script setup lang="ts">
import text from './little.vue?raw'
</script>

<template>
  <VBox>
    <Label v-for="(s, i) in text.split('\n')" :key="i">
      {{ i + 1 }}  {{ s }}
    </Label>
  </VBox>
</template>