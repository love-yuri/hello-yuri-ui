<script setup lang="ts">
import { ref } from 'yuri-ui'
const text = ref('晴天\n\n晴天')
</script>

<template>
  <VBox>
    <Label v-for="(s, i) in text.split('\n')" :key="i">
      第 {{ i + 1 }} 行 · {{ s }}
    </Label>
  </VBox>
</template>