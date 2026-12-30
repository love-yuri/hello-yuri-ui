<template>
  <HBox class="gap-2">
    <div class="solid" />
    <div class="tint" />
  </HBox>
</template>
<style scoped>
.solid, .tint {
  width: 64px; height: 48px;
  border-radius: 10px;
}
.solid { background: var(--color-indigo-500); }
.tint { background: rgba(99,102,241,0.35); }
</style>