<template>
  <span class="user">在线 · 橘子</span>
</template>
<style scoped>
.user {
  padding: 10px 26px 10px 14px;
  background: white;
  border-radius: 12px;
}
.user::after {
  content: "";
  right: 9px; top: 8px;
  width: 9px; height: 9px;
  background: #14b88e; border-radius: 5px;
}
</style>