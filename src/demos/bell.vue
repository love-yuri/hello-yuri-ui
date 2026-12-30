<script setup lang="ts">
const emit = defineEmits<{ ring: [] }>()
</script>

<template>
  <Button @click="emit('ring')">摇铃铛</Button>
</template>