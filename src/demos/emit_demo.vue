<script setup lang="ts">
import { ref } from 'yuri-ui'
import Bell from './bell.vue'
const rings = ref(0)
function hear(): void { rings.value++ }
</script>

<template>
  <VBox class="items-center gap-2">
    <h3>铃响 {{ rings }} 次</h3>
    <Bell @ring="hear" />
  </VBox>
</template>