<script>
    import { loc } from "../../../utils/loc";
    import ProsemirrorField from "../../fields/ProsemirrorField.svelte";
    let { app, context } = $props();
    let actor = $derived(context.actor);
</script>

<div class="container">
    <div class="row">
        <div class="col">
            <h2>
                {loc("DS.player.bio")}
            </h2>
            <ProsemirrorField doc={actor} path="system.biography"
            ></ProsemirrorField>
        </div>
    </div>
    <div class="row">
        <div class="col">
            <h2>
                {loc("DS.player.notes")}
            </h2>
            <ProsemirrorField doc={actor} path="system.notes"
            ></ProsemirrorField>
        </div>
    </div>
</div>

<style lang="scss" module>
    .col {
        display: flex;
        flex-direction: column;
    }
</style>
