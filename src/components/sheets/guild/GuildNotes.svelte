<script>
    import { stop } from "../../../utils/handlers";
    import ProsemirrorField from "../../fields/ProsemirrorField.svelte";
    import UpdateInput from "../../fields/UpdateInput.svelte";
    let { app, context } = $props();
    let actor = $derived(context.actor);
    
    // In general a journal view would probably be better
</script>

<div class="container">
    <div class="row">
        <div class="col">
            <h2>Notes</h2>
            <ProsemirrorField doc={actor} path="system.notes"></ProsemirrorField>
        </div>
    </div>
    {#if game.user.isGM}
    <div class="row">
        <div class="col">
            <h2>GM Notes</h2>
            <ProsemirrorField doc={actor} path="system.gm_notes"></ProsemirrorField>
        </div>
    </div>
    {/if}
</div>

<style lang="scss" module>
    .col {
        display: flex;
        flex-direction: column;
    }
</style>
