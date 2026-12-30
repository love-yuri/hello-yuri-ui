<script setup lang="ts">
import { ref } from 'yuri-ui'
const volume = ref(0.5)
</script>

<template>
  <VBox class="items-center gap-3">
    <Label>呼噜声 · {{ volume }}</Label>
    <Slider v-model="volume" width="208" />
  </VBox>
</template>