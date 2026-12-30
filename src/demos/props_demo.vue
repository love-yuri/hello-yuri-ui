<script setup lang="ts">
import { ref } from 'yuri-ui'
import Badge from './badge.vue'
const level = ref(1)
function grow(): void { level.value++ }
</script>

<template>
  <VBox class="items-center gap-2">
    <Badge name="橘子" :level="level" />
    <Button @click="grow">升级</Button>
  </VBox>
</template>