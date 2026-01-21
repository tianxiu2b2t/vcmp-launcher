<template>
    <div class="main-item-menu">
        1
    </div>
    <div class="sub-item-menu" v-if="value.children"></div>
</template>

<script lang="ts">
import { defineComponent } from 'vue';

export interface MainMenuItem {
    key: string;
    title: string;
    icon?: string;
    children?: SubMenuItem[];
}

export interface SubMenuItem {
    key: string;
    title: string;
}

export default defineComponent({
    name: 'MenuItem',
    props: {
        value: {
            type: Object as () => MainMenuItem,
            required: true
        }
    }
})
</script>