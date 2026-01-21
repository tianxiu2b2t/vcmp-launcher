<script lang="ts">
import { defineComponent } from 'vue'
import Ripple from './Ripple.vue';

export default defineComponent({
	name: 'Button',
	props: {
		text: {
			type: String,
			required: false,
			default: ''
		},
	},
	components: {
		Ripple
	},
	setup() {
	}
})
</script>

<template>
	<a class="btn"> {{ text }} </a>
</template>

<style>
.btn {
    display: inline-flex;
    -webkit-box-align: center;
    align-items: center;
    -webkit-box-pack: center;
    justify-content: center;
    position: relative;
    box-sizing: border-box;
    -webkit-tap-highlight-color: transparent;
    cursor: pointer;
    user-select: none;
    vertical-align: middle;
    appearance: none;
    font-family: inherit;
    font-weight: 500;
    font-size: 0.875rem;
    line-height: 1.75;
    text-transform: uppercase;
    min-width: 64px;
    background-color: var(--variant-outlinedBg);
    color: var(--variant-outlinedColor);
    --variant-textColor: #F4D1B4;
    --variant-outlinedColor: #F4D1B4;
    --variant-outlinedBorder: rgba(244, 209, 180, 0.5);
    --variant-containedColor: #000;
    --variant-containedBg: #F4D1B4;
    box-shadow: none;
    outline: 0px;
    margin: 0px;
    text-decoration: none;
    border-radius: 4px;
    padding: 5px 15px;
    border-width: 1px;
    border-style: solid;
    border-image: initial;
    border-color: var(--variant-outlinedBorder, currentColor);
    transition: background-color 250ms cubic-bezier(0.4, 0, 0.2, 1), box-shadow 250ms cubic-bezier(0.4, 0, 0.2, 1), border-color 250ms cubic-bezier(0.4, 0, 0.2, 1);
}

.btn:hover {
    --variant-containedBg: rgb(170, 146, 125);
    --variant-textBg: rgba(244, 209, 180, 0.08);
    --variant-outlinedBorder: #F4D1B4;
    --variant-outlinedBg: rgba(244, 209, 180, 0.08);
}
</style>
