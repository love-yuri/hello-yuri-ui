<script setup lang="ts">
const props = defineProps<{
  name: string
  level: number
}>()
</script>

<template>
  <h3>{{ name }} · Lv.{{ level }}</h3>
</template>