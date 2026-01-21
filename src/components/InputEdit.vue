<template>
    <div class="inputbox" v-bind:class="{ 'active': effect }">
        <label>{{ placeholder }}</label>
        <div class="inner-inputbox">
            <input
                :type="type"
                :name="input_name"
                :value="modelValue"
                @focus="isFocus = true"
                @blur="isFocus = false"
                @input="handleInput"
            >
            <fieldset>
                <legend>
                    <span>{{ placeholder }}</span>
                </legend>
            </fieldset>
        </div>
    </div>
</template>

<script lang="ts">
import { defineComponent, ref, watch } from 'vue'

export default defineComponent({
    name: 'InputEdit',

    props: {
        modelValue: {
            type: String,
            default: ''
        },
        input_name: {
            type: String,
            default: ''
        },
        type: {
            type: String,
            default: 'text'
        },
        placeholder: {
            type: String,
            default: 'Enter something'
        }
    },

    emits: ['update:modelValue'],

    setup(props, { emit }) {
        const isFocus = ref(false)
        const effect = ref(false)

        const applyEffect = () => {
            if (!isFocus.value && !props.modelValue) {
                effect.value = false
            } else {
                effect.value = true
            }
        }

        watch(isFocus, applyEffect)
        watch(() => props.modelValue, applyEffect)

        const handleInput = (event: Event) => {
            const value = (event.target as HTMLInputElement).value
            emit('update:modelValue', value)
        }

        return {
            isFocus,
            effect,
            handleInput
        }
    }
})
</script>

<style>
/* 样式保持原样，无需修改 */
.inputbox {
    display: inline-flex;
    flex-direction: column;
    position: relative;
    min-width: 0px;
    padding: 0px;
    margin: 0px;
    border: 0px;
    vertical-align: top;
    width: 100%;
}
.inputbox label {
    color: rgba(255, 255, 255, 0.7);
    font-size: 14px;
    font-family: inherit;
    font-weight: 400;
    line-height: 1.4375em;
    display: block;
    transform-origin: left top;
    text-overflow: ellipsis;
    position: absolute;
    left: 0px;
    top: 0px;
    z-index: 1;
    pointer-events: none;
    max-width: calc(100% - 24px);
    transform: translate(14px, 9px) scale(1);
    padding: 0px;
    white-space: nowrap;
    overflow: hidden;
    transition: color 200ms cubic-bezier(0, 0, 0.2, 1), transform 200ms cubic-bezier(0, 0, 0.2, 1), max-width 200ms cubic-bezier(0, 0, 0.2, 1);
}
.inputbox.active label {
    transform: translate(14px, -9px) scale(0.75);
}
.inner-inputbox {
    font-size: 14px;
    font-family: inherit;
    font-weight: 400;
    line-height: 1.4375em;
    color: rgb(255, 255, 255);
    box-sizing: border-box;
    cursor: text;
    display: inline-flex;
    -webkit-box-align: center;
    align-items: center;
    width: 100%;
    position: relative;
    border-radius: 4px;
}
.inner-inputbox input {
    font: inherit;
    letter-spacing: inherit;
    color: currentcolor;
    border: 0px;
    box-sizing: content-box;
    background: none;
    height: 1.4375em;
    margin: 0px;
    -webkit-tap-highlight-color: transparent;
    display: block;
    min-width: 0px;
    width: 100%;
    animation-name: mui-auto-fill-cancel;
    animation-duration: 10ms;
    padding: 8.5px 14px;
}
.inner-inputbox input:focus {
    outline: none;
}
.inner-inputbox fieldset {
    border-color: rgb(57, 57, 57);
    text-align: left;
    position: absolute;
    inset: -5px 0px 0px;
    margin: 0px;
    padding: 0px 8px;
    pointer-events: none;
    border-radius: inherit;
    border-style: solid;
    border-width: 1px;
    overflow: hidden;
    min-width: 0%;
}
.inner-inputbox fieldset legend {
    float: unset;
    width: auto;
    display: block;
    height: 11px;
    font-size: 0.75em;
    visibility: hidden;
    max-width: 0.01px;
    overflow: hidden;
    padding: 0px;
    transition: max-width 50ms cubic-bezier(0, 0, 0.2, 1);
    white-space: nowrap;
}
.inputbox.active .inner-inputbox fieldset legend {
    max-width: 100%;
}
.inner-inputbox fieldset legend span {
    padding-left: 5px;
    padding-right: 5px;
    display: inline-block;
    opacity: 0;
    visibility: visible;
}
.inner-inputbox:hover fieldset {
    border-color: rgb(244, 209, 180);
}
</style>
