<script setup lang="ts">
import { ref } from 'yuri-ui'
const steps = ref(['声明', '绑定', '校验'])
</script>

<template>
  <VBox class="items-center">
    <Label v-for="step in steps" :key="step"
           class="text-indigo-600">
      {{ step }}
    </Label>
  </VBox>
</template>