<script>
    import { stop } from "../../utils/handlers";
    import { loc } from "../../utils/loc";
    let { weapon, edit = false, strike = false, chat = true, view = true} = $props();
    import { resultTables } from "../../utils/roll.svelte";
    import DeleteButton from "../fields/DeleteButton.svelte";
    import EditButton from "../fields/EditButton.svelte";
    import Portrait from "../fields/Portrait.svelte";
    import SendToChatButton from "../fields/SendToChatButton.svelte";
    import ViewButton from "../fields/ViewButton.svelte";

    let table = $derived(
        resultTables()[weapon.system.attack_type] ?? resultTables()["attack_i"],
    );
    let table_name = $derived(loc(table.label));
</script>

<div class="weapon">
    <Portrait doc={weapon} {edit} height="var(--gear-portrait-size)" />
    <div class="body">
        <h2>{weapon.name}</h2>
        <p>{table_name}</p>
        <p class="tags">{weapon.system.tags}</p>
    </div>
    {#if strike}
        <button
            class="elevated"
            onclick={(e) => (stop(e), weapon.system.beginAttack())}
        >
            Strike!
        </button>
    {/if}
    {#if edit}
        <EditButton doc={weapon} />
        <DeleteButton doc={weapon} />
    {:else if view}
        <ViewButton doc={weapon} />
    {/if}
    {#if chat}
        <SendToChatButton doc={weapon} />
    {/if}
</div>

<style lang="scss">
    .weapon {
        width: 100%;
        display: flex;
        flex-direction: row;
        align-items: center;

        .body {
            flex: 1;
            height: 100%;

            p {
                margin: 0px;
            }
        }

        border: 1px solid black;
        padding-right: 5px;
    }
</style>
