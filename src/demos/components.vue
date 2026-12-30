<script setup lang="ts">
import { ref } from 'yuri-ui'
import ToggleChip from './toggle_chip.vue'
const light = ref(true)
</script>

<template>
  <VBox class="items-center gap-3">
    <h3>{{ light ? '开着小夜灯' : '关灯睡觉' }}</h3>
    <ToggleChip v-model:checked="light" />
  </VBox>
</template>