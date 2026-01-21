<!-- <template>
    <div class="ct-menu">
        <div
          v-for="(item, idx) in menu"
          :key="item.key"
          class="ct-menu-block"
        >
            <!-- 主菜单项 --
            <div
              class="ct-menu-item"
              :class="{ active: activeIndex === idx }"
              @click="clickItem(idx)"
            >
                <div class="ct-menu-item-l">
                    <component :is="item.icon" class="ct-menu-item-icon" />
                    <div class="ct-menu-item-title">
                        {{ resolveTitle(item.title) }}
                    </div>
                </div>
                <component v-if="item.children?.length" class="ct-menu-item-arrow" />
            </div>
          
            <!-- 子菜单项（仅当前激活项展开） --
            <div
              v-if="activeIndex === idx && item.children?.length"
              class="ct-menu-sub-items"
              :style="{ height: 'auto' }"
            >
                <div
                  v-for="(child, cidx) in item.children"
                  :key="child.key"
                  class="ct-menu-sub-item"
                  :class="{ active: activeChildIndex[idx] === cidx }"
                  @click.stop="clickSubItem(idx, cidx)"
                >
                    <span class="ct-menu-sub-item-icon" />
                    <span>{{ resolveTitle(child.title) }}</span>
                </div>
            </div>
        </div>
    </div>
</template> -->


<!-- <script setup lang="ts">
import { ref, watch } from 'vue';
import { useRouter, useRoute } from 'vue-router';
//import ArrowDown from './icons/ArrowDown.vue'; // 替换为你的箭头图标组件
import { useI18n } from 'vue-i18n';

interface MenuChild {
    title: string;
    key: string;
    defaultRoute?: boolean;
}

interface MenuItem {
    icon?: any;
    title: string;
    key: string;
    defaultRoute?: boolean;
    children?: MenuChild[];
}

const props = defineProps<{
    menu: MenuItem[];
    route?: string;
}>();

const router = useRouter();
const route = useRoute();

const activeIndex = ref<number | null>(null);
const activeChildIndex = ref<Record<number, number>>({});
const { t } = useI18n();
const currentPath = (() => {
    let path = props.route ?? route.path;
    // remove suffix '/'
    while (path.endsWith('/')) {
        path = path.slice(0, -1);
    }
    return path;
})();


function pushRoute(
    key: string,
    sub_key?: string
) {
    let route = key;
    if (sub_key) {
        route += "/" + sub_key;
    }
    router.push(`${currentPath}/${route}`);
}

function resolveTitle(title: string): string {
    if (title.startsWith('i18n:')) {
        return t(title.slice(5));
    }
    return title;
}

function clickItem(idx: number) {
    activeIndex.value = idx;
    const item = props.menu[idx];
    if (!item.children?.length) {
        pushRoute(item.key);
    } else {
        // 展开子菜单并激活第一个
        activeChildIndex.value[idx] = 0;
        pushRoute(item.key, item.children[0].key);
    }
}

function clickSubItem(idx: number, cidx: number) {
    activeChildIndex.value[idx] = cidx;
    const parent = props.menu[idx];
    const child = parent.children?.[cidx];
    if (child) {
        pushRoute(parent.key, child.key);
    }
}

// 自动激活默认路由
watch(
    () => route.path,
    (path) => {
        const targetPath = path.replace(currentPath, '');

        for (let i = 0; i < props.menu.length; i++) {
            const item = props.menu[i];
            if (targetPath.startsWith(item.key)) {
                activeIndex.value = i;

                if (item.children?.length) {
                    const subPath = targetPath.slice(item.key.length);
                    for (let j = 0; j < item.children.length; j++) {
                        if (subPath.startsWith(item.children[j].key)) {
                            activeChildIndex.value[i] = j;
                            break;
                        }
                    }
                }

                break;
            }
        }
    },
    { immediate: true }
);
</script> -->

<!-- <style scoped>
.ct-menu {
    position: fixed;
    width: 240px; /* 可根据 merged.width 动态设置 */
    height: 100%;
    transition: transform 0.3s, opacity 0.3s;
    transform: translateX(0%);
    opacity: 1;
    padding: 12px 16px;
    background: var(--background);
}

.ct-menu.action {
    transform: translateX(-100%);
    opacity: 0;
}

.ct-menu-item {
    display: flex;
    align-items: center;
    padding: 8px 0;
    cursor: pointer;
    border-radius: 8px;
    justify-content: space-between;
    color: var(--color);
    fill: var(--color);
    transition: all var(--transition);
}

.ct-menu-item-l {
    margin-left: 8px;
    display: flex;
    align-items: center;
    gap: 8px;
}

.ct-menu-item:hover {
    color: var(--main-color);
    fill: var(--main-color);
}

.ct-menu-item-icon {
    width: 16px;
    height: 16px;
}

.ct-menu-item-arrow {
    width: 20px;
    height: 20px;
    transform: rotate(-90deg);
    transition: transform var(--transition);
}

.ct-menu-item.active .ct-menu-item-arrow {
    transform: rotate(0deg);
}

.ct-menu-item.active {
    color: var(--dark-color);
    fill: var(--dark-color);
    background: var(--main-color);
}

.ct-menu-sub-items {
    width: 100%;
    height: 0px;
    overflow: hidden;
    transition: height var(--transition);
    color: var(--color);
}

.ct-menu-sub-item {
    padding-left: 12px;
    display: flex;
    align-items: center;
    cursor: pointer;
    height: 32px;
}

.ct-menu-sub-item-icon {
    background: var(--color);
    width: 6px;
    height: 6px;
    border-radius: 100%;
    margin-right: 8px;
    font-size: 10px;
}

.ct-menu-sub-item:hover {
    color: var(--color);
}

.ct-menu-sub-item.active {
    color: var(--color);
    font-weight: bold;
}

.ct-menu-sub-item.active .ct-menu-sub-item-icon {
    background: var(--main-color);
    width: 8px;
    height: 8px;
    margin-right: 7px;
    margin-left: -1px;
}

</style> -->


<template>
    <MenuItem v-for="value in menus" :value="value"/>
</template>

<script lang="ts">
import { defineComponent } from 'vue';
import MenuItem, { MainMenuItem } from './MenuItem.vue';

export default defineComponent({
    components: {
        MenuItem,
    },
    props: {
        menus: {
            type: Array as () => MainMenuItem[],
            required: true,
        }
    }
})
</script>