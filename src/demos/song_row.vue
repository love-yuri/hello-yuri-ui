<script setup lang="ts">
import { toRefs } from 'yuri-ui';

const props = defineProps<{
  title: string;
  artist: string;
  liked: boolean;
  active?: boolean;
}>();
const { title: heading, artist: singer, liked: isLiked, active: isActive } = toRefs(props);
const emit = defineEmits<{
  'toggle-like': [];
  'select': [];
}>();

function like(): void {
  emit('toggle-like');
}
</script>

<template>
  <div class="row" :class="{ current: isActive }">
    <VBox class="meta" spacing="2">
      <span class="title">{{ heading }}</span>
      <span class="artist">{{ singer }}</span>
    </VBox>
    <Button @click="like">{{ isLiked ? '已收藏' : '收藏' }}</Button>
    <Button @click="emit('select')">播放</Button>
  </div>
</template>

<style scoped>
.row {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 8px 12px;
  border-radius: 10px;
  background-color: #f8fafc;
}
.current {
  background-color: #eef2ff;
}
.meta {
  flex: 1;
}
.title {
  font-size: 14px;
  font-weight: 700;
  color: #0f172a;
}
.artist {
  font-size: 12px;
  color: #64748b;
}
</style>

<preview lang="json">
{
  "width": 420,
  "height": 80,
  "title": "SongRow",
  "props": {
    "title": "春日来信",
    "artist": "南风",
    "liked": true,
    "active": true
  }
}
</preview>
