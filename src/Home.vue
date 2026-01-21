<script lang="ts" setup>
import Menu from './components/Menu.vue';
import { MainMenuItem } from './components/MenuItem.vue';

const menu: MainMenuItem[] = [
    {
        key: '/home',
        title: 'i18n:home',
    },
    {
        key: '/servers',
        title: 'i18n:servers',
        children: [
            {
                key: '/servers/favourite',
                title: 'i18n:servers_favourite',
            },
            {
                key: '/servers/internet',
                title: 'i18n:servers_internet',
            }
        ]
    }
];

</script>

<template>
    <Menu :menus="menu"/>
</template>