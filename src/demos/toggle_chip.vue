<script setup lang="ts">
const props = defineProps<{ checked: boolean }>()
const emit = defineEmits<{ 'update:checked': [boolean] }>()

function toggle(): void {
  emit('update:checked', !props.checked)
}
</script>

<template>
  <Button @click="toggle">切换小夜灯</Button>
</template>